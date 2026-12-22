import { readdirSync, readFileSync, existsSync } from 'node:fs';
import { join, relative, resolve } from 'node:path';
import { defineCollection } from 'astro:content';
import type { Loader } from 'astro/loaders';
import { z } from 'astro/zod';
import { docs } from '@slopkit/brand/content';

/** The pack's skill folders, one level above this site. */
const SKILLS_DIR = resolve(process.cwd(), '../skills');

/** Where the site links a skill's other files; it serves only SKILL.md itself. */
export const SOURCE_URL = 'https://github.com/slopkit/skills/blob/main/skills';

/**
 * Split a SKILL.md into its front matter fields and body. Values are taken
 * as written after the first colon, like the skills CLI reads them, so a
 * description may hold colons without YAML quoting.
 */
function parseSkill(path: string, text: string) {
  const match = text.match(/^---\n([\s\S]*?)\n---\n?([\s\S]*)$/);
  if (!match) throw new Error(`missing front matter: ${path}`);
  const fields: Record<string, string> = {};
  for (const line of match[1].split('\n')) {
    const colon = line.indexOf(':');
    if (colon < 0) throw new Error(`bad front matter line in ${path}: ${line}`);
    fields[line.slice(0, colon).trim()] = line.slice(colon + 1).trim();
  }
  return { fields, body: match[2] };
}

/** One entry per skills/<name>/SKILL.md, rendered as Markdown. */
function skillsLoader(): Loader {
  return {
    name: 'skills',
    load: async ({ store, parseData, renderMarkdown, generateDigest, watcher, logger }) => {
      const sync = async () => {
        store.clear();
        for (const name of readdirSync(SKILLS_DIR).sort()) {
          const filePath = join(SKILLS_DIR, name, 'SKILL.md');
          if (!existsSync(filePath)) continue;
          const text = readFileSync(filePath, 'utf8');
          const { fields, body } = parseSkill(filePath, text);
          if (fields.name !== name) throw new Error(`name mismatch: folder ${name}, front matter ${fields.name}`);
          const data = await parseData({
            id: name,
            data: {
              name: fields.name,
              description: fields.description,
              disableModelInvocation: fields['disable-model-invocation'] ?? 'unset',
            },
          });
          // The skill page has its own sections (#files, #synopsis); prefix the
          // body's heading ids and in-page links so they cannot collide.
          const rendered = await renderMarkdown(body);
          rendered.html = rendered.html
            .replace(/ id="([^"]+)"/g, ' id="skill-$1"')
            .replace(/ href="#([^"]+)"/g, ' href="#skill-$1"')
            // Links to sibling files (SOURCES.md, references/...) go to the source.
            .replace(/ href="(?![a-z][a-z0-9+.-]*:|[#/])([^"]+)"/g, ` href="${SOURCE_URL}/${name}/$1"`)
            // Task-list boxes in a skill are read-only text, not controls.
            .replace(/<input([^>]*type="checkbox"[^>]*)>/g, '<input$1 aria-hidden="true" tabindex="-1">');
          store.set({ id: name, data, body, filePath: relative(process.cwd(), filePath), digest: generateDigest(text), rendered });
        }
        logger.info(`${store.keys().length} skills`);
      };
      await sync();
      watcher?.add(SKILLS_DIR);
      watcher?.on('change', (path) => path.startsWith(SKILLS_DIR) && sync());
    },
  };
}

const skills = defineCollection({
  loader: skillsLoader(),
  schema: z.object({
    name: z.string(),
    description: z.string(),
    disableModelInvocation: z.string(),
  }),
});

export const collections = { docs, skills };
