import { existsSync, readdirSync, readFileSync } from 'node:fs';
import { defineConfig } from 'astro/config';
import slopkit from '@slopkit/brand';

// /llms.txt lists every skill with its raw SKILL.md, read from ../skills.
const skillsDir = new URL('../skills/', import.meta.url);
const skills = readdirSync(skillsDir)
  .filter((name) => existsSync(new URL(`${name}/SKILL.md`, skillsDir)))
  .sort()
  .map((name) => {
    const text = readFileSync(new URL(`${name}/SKILL.md`, skillsDir), 'utf8');
    const description = text.match(/^description:\s*(.*)$/m)?.[1].trim() ?? '';
    return `- [${name}](https://skills.slopkit.dev/skills/${name}/SKILL.md): ${description}`;
  });

export default defineConfig({
  // Inline the page CSS so long skill pages do not wait on a stylesheet
  // request before the first paint.
  build: { inlineStylesheets: 'always' },
  integrations: [
    slopkit({
      product: 'skills',
      nav: [
        { label: 'Get started', href: '/start/' },
        { label: 'Skills', href: '/skills/' },
      ],
      roast: { projectId: '416', projectPath: 'slopkit/skills' },
      llms: {
        notes: `## Skills

Each link is the skill's SKILL.md as published. To install one skill instead of the pack, pass \`--skill <name>\` to \`npx skills add\`.

${skills.join('\n')}`,
      },
    }),
  ],
});
