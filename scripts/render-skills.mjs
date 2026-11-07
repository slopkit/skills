#!/usr/bin/env node
/**
 * Renders `<!-- fragment:NAME -->` blocks in every SKILL.md from
 * `fragments/NAME.md`, so a rule that several skills must carry appears in
 * each of them byte for byte.
 *
 *   node scripts/render-skills.mjs          rewrite the skill files
 *   node scripts/render-skills.mjs --check  exit 1 when any block differs
 *
 * A lone marker is expanded to the full block. A marker that already has a
 * closing marker has only its body replaced. Nothing outside the markers is
 * touched.
 */
import { readFile, writeFile, readdir, stat } from "node:fs/promises";
import { join, dirname, relative } from "node:path";
import { fileURLToPath } from "node:url";

const ROOT = join(dirname(fileURLToPath(import.meta.url)), "..");
const FRAGMENTS = join(ROOT, "fragments");
const SKILLS = join(ROOT, "skills");
const CHECK = process.argv.includes("--check");

const NAME = "([a-z0-9_-]+)";
const OPEN_LINE = new RegExp(`^<!--\\s*fragment:${NAME}\\s*-->$`);
const CLOSE_LINE = new RegExp(`^<!--\\s*/fragment:${NAME}\\s*-->$`);

async function fragmentBodies() {
  const bodies = new Map();
  for (const entry of await readdir(FRAGMENTS)) {
    if (!entry.endsWith(".md")) continue;
    bodies.set(entry.slice(0, -3), (await readFile(join(FRAGMENTS, entry), "utf8")).trim());
  }
  return bodies;
}

async function skillFiles(dir) {
  const found = [];
  for (const entry of await readdir(dir)) {
    const path = join(dir, entry);
    if ((await stat(path)).isDirectory()) {
      found.push(...(await skillFiles(path)));
    } else if (entry === "SKILL.md") {
      found.push(path);
    }
  }
  return found;
}

function render(text, bodies) {
  const lines = text.split("\n");
  const out = [];
  const problems = [];

  for (let i = 0; i < lines.length; i += 1) {
    const open = lines[i].match(OPEN_LINE);
    if (!open) {
      out.push(lines[i]);
      continue;
    }

    const name = open[1];
    const body = bodies.get(name);
    if (body === undefined) {
      problems.push(`unknown fragment "${name}" (no fragments/${name}.md)`);
      out.push(lines[i]);
      continue;
    }

    let closeAt = -1;
    for (let j = i + 1; j < lines.length; j += 1) {
      const close = lines[j].match(CLOSE_LINE);
      if (close) {
        if (close[1] !== name) {
          problems.push(
            `fragment "${name}" is closed by "/fragment:${close[1]}" at line ${j + 1}`,
          );
        }
        closeAt = j;
        break;
      }
      if (OPEN_LINE.test(lines[j])) break;
    }

    out.push(`<!-- fragment:${name} -->`, ...body.split("\n"), `<!-- /fragment:${name} -->`);
    if (closeAt >= 0) i = closeAt;
  }

  return { text: out.join("\n"), problems };
}

async function main() {
  const bodies = await fragmentBodies();
  const problems = [];
  const changed = [];

  for (const path of await skillFiles(SKILLS)) {
    const rel = relative(ROOT, path);
    const before = await readFile(path, "utf8");
    const result = render(before, bodies);
    problems.push(...result.problems.map((problem) => `${rel}: ${problem}`));

    if (result.text !== before) {
      changed.push(rel);
      if (!CHECK) await writeFile(path, result.text, "utf8");
    }
  }

  for (const problem of problems) console.error(problem);
  if (problems.length > 0) process.exit(1);

  if (CHECK) {
    for (const path of changed) {
      console.error(
        `${path}: fragment block is stale — run \`node scripts/render-skills.mjs\``,
      );
    }
    if (changed.length > 0) process.exit(1);
    console.log("fragments: every skill block matches fragments/");
    return;
  }

  console.log(
    changed.length > 0
      ? `fragments: updated ${changed.join(", ")}`
      : "fragments: nothing to update",
  );
}

await main();
