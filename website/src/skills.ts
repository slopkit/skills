/**
 * The pack as the site sees it: skill groups, the product-audit Categories,
 * and helpers that read each skill's SKILL.md. Every description and Check on
 * the site comes from the skill files, so the site cannot drift from the pack.
 */
import { readdirSync, readFileSync, statSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { getCollection, type CollectionEntry } from 'astro:content';
import { SOURCE_URL } from './content.config.ts';

export { SOURCE_URL };
export const INSTALL = "npx skills add https://github.com/slopkit/skills.git --skill '*' --yes";

export const AUDIT = 'product-audit';
export const AUDIT_CATEGORIES = [
  'seo',
  'agent-readiness',
  'positioning',
  'onboarding-docs',
  'community',
  'launch-distribution',
  'analytics-feedback',
  'trust-legal',
  'release-reliability',
  'supply-chain-security',
  'accessibility',
  'performance',
  'conversion-activation',
];
const AUDIT_CATEGORY_SKILLS = new Set(AUDIT_CATEGORIES.map((c) => `${AUDIT}-${c}`));

export interface Group {
  id: string;
  name: string;
  line: string;
  skills: string[];
}

/**
 * Skill groups drive the home page, the skill index and each skill page's
 * breadcrumb. "Category" is reserved for audit areas inside product-audit.
 */
export const GROUPS: Group[] = [
  {
    id: 'writing',
    name: 'Writing',
    line: 'Plans, docs, pull requests, commits and changelogs. You name the skill you want; each one reads write-tech-core first.',
    skills: [
      'write-tech-core',
      'write-tech-spec',
      'write-tech-epic-plan',
      'write-tech-task-plan',
      'write-tech-pr-description',
      'write-tech-pr-description-docs',
      'write-tech-pr-comment',
      'write-tech-commit-message',
      'write-tech-changelog',
      'write-tech-getting-started',
      'write-tech-how-to',
      'write-tech-reference',
      'write-tech-readme',
      'write-tech-blog-post',
      'write-tech-landing',
      'slopkit-landing',
    ],
  },
  {
    id: 'shipping',
    name: 'Shipping',
    line: 'Deploy with SlopKit Push, then tag, publish and check a release through to the website, and keep a product site true to its release.',
    skills: ['slopkit-push', 'slopkit-release', 'forge-release', 'cram', 'release-website', 'slopkit-website'],
  },
  {
    id: 'analytics',
    name: 'Analytics',
    line: 'Add events and metrics to a product, then build SlopKit Analytics pages from them.',
    skills: ['analytics-instrument', 'analytics-page'],
  },
  {
    id: 'testing',
    name: 'Testing',
    line: 'Write, run and debug end-to-end tests with SlopKit Hunt, and move the clock with SlopKit Jetlag instead of waiting.',
    skills: ['hunt', 'jetlag'],
  },
  {
    id: 'pile',
    name: 'Pile',
    line: 'Work in a Thread on SlopKit Pile: wait for Checks, ask people, hand on a Stage and land.',
    skills: ['pile'],
  },
  {
    id: 'product',
    name: 'Product',
    line: 'Find what a product still lacks before or after launch, and get a list of prompts that fix it.',
    skills: [AUDIT, ...AUDIT_CATEGORIES.map((c) => `${AUDIT}-${c}`)],
  },
  {
    id: 'tooling',
    name: 'Tooling',
    line: 'Fix a skill that gave a bad result, get a skill another one needs, ask an agent that has read a product’s docs, keep a session log, and publish a page someone can comment on.',
    skills: ['refining-skills', 'skill-retrieval', 'ask', 'mem', 'quickpage'],
  },
];

export type Skill = CollectionEntry<'skills'>;

/** Every published skill, by name. A grouped skill without a folder is left out. */
export async function skillMap(): Promise<Map<string, Skill>> {
  const entries = await getCollection('skills');
  const byName = new Map(entries.map((e) => [e.id, e]));
  const grouped = new Set(GROUPS.flatMap((g) => g.skills));
  for (const name of byName.keys()) {
    if (!grouped.has(name)) console.warn(`skills: ${name} is not in any skill group; add it to GROUPS in src/skills.ts`);
  }
  return byName;
}

export function groupSkills(group: Group, skills: Map<string, Skill>): Skill[] {
  return group.skills.flatMap((n) => (skills.has(n) ? [skills.get(n)!] : []));
}

export function groupOf(name: string): Group {
  const group = GROUPS.find((g) => g.skills.includes(name));
  if (!group) throw new Error(`skill not in any group: ${name}`);
  return group;
}

export const isAuditCategory = (name: string) => AUDIT_CATEGORY_SKILLS.has(name);

export const countLabel = (n: number) => (n === 1 ? '1 skill' : `${n} skills`);

export function invocationLabel(skill: Skill): string {
  return skill.data.disableModelInvocation === 'true' ? 'You name it' : 'Agent applies';
}

/** First sentence of a description, cut at a clause boundary. */
export function oneLine(description: string, limit = 170): string {
  let first = description.trim().split(/(?<=[.!?])\s+/, 1)[0];
  first = first.split('; ')[0];
  const dash = first.indexOf(' — ');
  if (dash >= 0) {
    const head = first.slice(0, dash);
    first = head.length < 45 ? `${head}: ${first.slice(dash + 3)}` : head;
  }
  first = first.replace(/[.;: ]+$/, '');
  if (first.length > limit) {
    const cut = first.slice(0, limit);
    const stop = Math.max(cut.lastIndexOf(', '), cut.lastIndexOf('; '));
    first = stop > 40 ? cut.slice(0, stop) : cut.slice(0, cut.lastIndexOf(' '));
    first = first.replace(/[,;: ]+$/, '');
  }
  return `${first}.`;
}

const escape = (text: string) =>
  text.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

/** Escape text and render `code` spans, for set:html. */
export function inline(text: string): string {
  return escape(text)
    .split('`')
    .map((part, i) => (i % 2 ? `<code>${part}</code>` : part))
    .join('');
}

/** The Covers column of the Categories table in product-audit's SKILL.md. */
export function auditCovers(skills: Map<string, Skill>): Map<string, string> {
  const covers = new Map<string, string>();
  for (const line of (skills.get(AUDIT)?.body ?? '').split('\n')) {
    const m = line.match(/^\|\s*([a-z-]+)\s*\|\s*`(product-audit-[a-z-]+)`\s*\|\s*(.+?)\s*\|\s*$/);
    if (m) covers.set(m[2], m[3]);
  }
  return covers;
}

/** What a Category covers: the product-audit table, else the skill's own one line. */
export function coverOf(name: string, skills: Map<string, Skill>, covers: Map<string, string>): string | undefined {
  const skill = skills.get(name);
  return covers.get(name) ?? (skill ? oneLine(skill.data.description).replace(/\.$/, '') : undefined);
}

export interface Check {
  id: string;
  check: string;
  applies: string;
  verify: string;
}

/** Rows of the Checklist table in one audit Category skill, minus retired ones. */
export function auditChecks(skill: Skill): Check[] {
  const rows: Check[] = [];
  for (const line of (skill.body ?? '').split('\n')) {
    if (!/^\|\s*[a-z-]+-\d+\s*\|/.test(line)) continue;
    const cells = line
      .trim()
      .split(/(?<!\\)\|/)
      .slice(1, -1)
      .map((c) => c.trim().replace(/\\\|/g, '|'));
    if (cells.length !== 4) throw new Error(`bad Checklist row in ${skill.id}: ${line}`);
    const [id, check, applies, verify] = cells;
    if (check.startsWith('Retired')) continue;
    rows.push({ id, check, applies, verify });
  }
  if (!rows.length) throw new Error(`no Checklist rows in ${skill.id}`);
  return rows;
}

/** Files in the skill folder besides SKILL.md, subfolders such as references/ included. */
export function siblingFiles(skill: Skill): string[] {
  const root = dirname(resolve(skill.filePath!));
  const walk = (rel: string): string[] =>
    readdirSync(join(root, rel)).flatMap((f) => {
      const path = rel ? `${rel}/${f}` : f;
      return statSync(join(root, path)).isDirectory() ? walk(path) : [path];
    });
  return walk('').filter((f) => f !== 'SKILL.md').sort();
}

/** The SKILL.md file as published, front matter included. */
export const skillSource = (skill: Skill) => readFileSync(resolve(skill.filePath!), 'utf8');
