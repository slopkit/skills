#!/usr/bin/env python3
"""Render skill index and per-skill reference pages from skills/*/SKILL.md."""

from __future__ import annotations

import html
from pathlib import Path

from chrome import FOOTER, HEAD, NAV, TAIL

ROOT = Path(__file__).resolve().parents[1]
SKILLS_SRC = ROOT / "skills"
OUT = Path(__file__).resolve().parent

ORDER = [
    "write-tech-core",
    "write-tech-spec",
    "write-tech-epic-plan",
    "write-tech-task-plan",
    "write-tech-pr-description",
    "write-tech-pr-description-docs",
    "write-tech-blog-post",
    "write-tech-getting-started",
    "write-tech-how-to",
    "write-tech-reference",
    "write-tech-readme",
    "write-tech-pr-comment",
    "write-tech-commit-message",
    "write-tech-changelog",
    "write-tech-landing",
    "refining-skills",
    "slopkit-push",
    "analytics-page",
    "analytics-instrument",
    "mem",
    "quickpage",
    "slopkit-release",
    "cram",
    "forge-release",
    "release-website",
]


def parse_skill(path: Path) -> dict[str, str]:
    text = path.read_text()
    if not text.startswith("---\n"):
        raise SystemExit(f"missing front matter: {path}")
    _, fm, _body = text.split("---", 2)
    fields: dict[str, str] = {}
    for line in fm.strip().splitlines():
        key, sep, value = line.partition(":")
        if not sep:
            raise SystemExit(f"bad front matter line in {path}: {line}")
        fields[key.strip()] = value.strip()
    return {
        "name": fields["name"],
        "description": fields["description"],
        "disable_model_invocation": fields.get("disable-model-invocation", "unset"),
        "full": text,
    }


def nav(current: str) -> str:
    start = ' aria-current="page"' if current == "start" else ""
    skills = ' aria-current="page"' if current == "skills" else ""
    return NAV.format(start_current=start, skills_current=skills)


def page_shell(title: str, description: str, url: str, current: str, body: str) -> str:
    return (
        HEAD.format(title=html.escape(title), description=html.escape(description), url=url)
        + nav(current)
        + body
        + TAIL
    )


def related_items(current: str) -> str:
    items = []
    for name in ORDER:
        if name == current:
            continue
        items.append(
            f'        <li><a href="/skills/{html.escape(name)}/"><code>{html.escape(name)}</code></a></li>'
        )
    return "\n".join(items)


def render_skill(skill: dict[str, str]) -> str:
    name = skill["name"]
    description = skill["description"]
    disable = skill["disable_model_invocation"]
    if disable == "unset":
        invocation = (
            "The YAML description states when to use this skill. "
            "<code>disable-model-invocation</code> is unset."
        )
        disable_html = "unset"
    elif name == "write-tech-core":
        invocation = (
            "Shared rules for the write-tech family. Focused write-tech skills read this file first. "
            f"<code>disable-model-invocation</code> is <code>{html.escape(disable)}</code>."
        )
        disable_html = f"<code>{html.escape(disable)}</code>"
    else:
        invocation = (
            "User-invoked. Name this skill when you want the agent to apply it. "
            f"<code>disable-model-invocation</code> is <code>{html.escape(disable)}</code>."
        )
        disable_html = f"<code>{html.escape(disable)}</code>"

    body = f"""  <main class="page start-layout">
    <nav class="side-nav" aria-label="On this page">
      <a href="#synopsis">Synopsis</a>
      <a href="#front-matter">Front matter</a>
      <a href="#full-contents">Full contents</a>
      <a href="#related">Related</a>
    </nav>

    <article class="docs-body">
      <h1><code>{html.escape(name)}</code></h1>
      <p class="prose-wide">{html.escape(description)}</p>

      <h2 id="synopsis">Synopsis</h2>
      <p>{invocation}</p>
      <p>Source file: <code>skills/{html.escape(name)}/SKILL.md</code>.</p>

      <h2 id="front-matter">Front matter</h2>
      <dl class="ref-fields">
        <div>
          <dt>name</dt>
          <dd><code>{html.escape(name)}</code></dd>
        </div>
        <div>
          <dt>description</dt>
          <dd>{html.escape(description)}</dd>
        </div>
        <div>
          <dt>disable-model-invocation</dt>
          <dd>{disable_html}</dd>
        </div>
      </dl>

      <h2 id="full-contents">Full contents</h2>
      <pre class="skill-source"><code>{html.escape(skill["full"])}</code></pre>

      <h2 id="related">Related</h2>
      <ul class="related-list">
{related_items(name)}
      </ul>
    </article>
  </main>

  <div class="page">
{FOOTER}  </div>
"""
    return page_shell(
        title=f"{name}. SlopKit Skills",
        description=description,
        url=f"https://skills.slopkit.dev/skills/{name}/",
        current="skills",
        body=body,
    )


def render_index(skills: list[dict[str, str]]) -> str:
    rows = []
    for i, skill in enumerate(skills, start=1):
        name = html.escape(skill["name"])
        desc = html.escape(skill["description"])
        rows.append(
            f"""          <li>
            <a href="/skills/{name}/">
              <span class="sheet-n">{i:02d}</span>
              <span>
                <span class="sheet-name">{name}</span>
                <span class="sheet-desc">{desc}</span>
              </span>
            </a>
          </li>"""
        )
    body = f"""  <main class="page start-layout">
    <nav class="side-nav" aria-label="Skills">
{chr(10).join(f'      <a href="/skills/{html.escape(s["name"])}/">{html.escape(s["name"])}</a>' for s in skills)}
    </nav>

    <article class="docs-body">
      <h1>Skills</h1>
      <p class="prose-wide">Each page uses the same reference layout: synopsis, YAML front matter, the full <code>SKILL.md</code>, then links to the rest of the pack.</p>
      <ol class="skill-index">
{chr(10).join(rows)}
      </ol>
    </article>
  </main>

  <div class="page">
{FOOTER}  </div>
"""
    return page_shell(
        title="Skills. SlopKit Skills",
        description="Reference for each skill in the SlopKit Skills pack, including the full SKILL.md.",
        url="https://skills.slopkit.dev/skills/",
        current="skills",
        body=body,
    )


def main() -> None:
    skills = []
    for name in ORDER:
        src = SKILLS_SRC / name / "SKILL.md"
        skill = parse_skill(src)
        if skill["name"] != name:
            raise SystemExit(f"name mismatch: dir {name} yaml {skill['name']}")
        skills.append(skill)

    index_dir = OUT / "skills"
    index_dir.mkdir(parents=True, exist_ok=True)
    (index_dir / "index.html").write_text(render_index(skills))

    for skill in skills:
        dest = OUT / "skills" / skill["name"]
        dest.mkdir(parents=True, exist_ok=True)
        (dest / "index.html").write_text(render_skill(skill))
        print(f"wrote {dest / 'index.html'}")


if __name__ == "__main__":
    main()
