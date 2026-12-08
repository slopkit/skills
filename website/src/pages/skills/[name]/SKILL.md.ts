import type { APIRoute, GetStaticPaths } from 'astro';
import { getCollection } from 'astro:content';
import { skillSource, type Skill } from '../../../skills.ts';

/** Each skill's SKILL.md as published, for agents and /llms.txt. */
export const getStaticPaths = (async () =>
  (await getCollection('skills')).map((skill) => ({ params: { name: skill.id }, props: { skill } }))) satisfies GetStaticPaths;

export const GET: APIRoute = ({ props }) =>
  new Response(skillSource((props as { skill: Skill }).skill), {
    headers: { 'Content-Type': 'text/markdown; charset=utf-8' },
  });
