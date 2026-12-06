#!/usr/bin/env python3
"""Render the skill index, per-skill pages, and the generated blocks in the
home and getting-started pages from skills/*/SKILL.md.

A skill listed in GROUPS whose folder does not exist yet is skipped with a
warning, so the site can be rebuilt while skills are still being written.
"""

from __future__ import annotations

import html
import re
import sys
from pathlib import Path

from chrome import FOOTER, HEAD, NAV, TAIL

ROOT = Path(__file__).resolve().parents[1]
SKILLS_SRC = ROOT / "skills"
OUT = Path(__file__).resolve().parent
SOURCE_URL = "https://gitlab.techtailors.net/slopkit/skills/-/blob/main/skills"

AUDIT = "product-audit"
AUDIT_CATEGORIES = [
    "seo",
    "agent-readiness",
    "positioning",
    "onboarding-docs",
    "community",
    "launch-distribution",
    "analytics-feedback",
    "trust-legal",
    "release-reliability",
    "supply-chain-security",
    "accessibility",
    "performance",
    "conversion-activation",
]

# Skill groups drive the home page, the skill index, and each skill page's
# breadcrumb. "Category" is reserved for audit areas inside product-audit.
GROUPS = [
    {
        "id": "writing",
        "name": "Writing",
        "line": "Plans, docs, pull requests, commits and changelogs. You name the skill you want; each one reads write-tech-core first.",
        "skills": [
            "write-tech-core",
            "write-tech-spec",
            "write-tech-epic-plan",
            "write-tech-task-plan",
            "write-tech-pr-description",
            "write-tech-pr-description-docs",
            "write-tech-pr-comment",
            "write-tech-commit-message",
            "write-tech-changelog",
            "write-tech-getting-started",
            "write-tech-how-to",
            "write-tech-reference",
            "write-tech-readme",
            "write-tech-blog-post",
            "write-tech-landing",
        ],
    },
    {
        "id": "shipping",
        "name": "Shipping",
        "line": "Deploy with SlopKit Push, then tag, publish and check a release through to the website.",
        "skills": ["slopkit-push", "slopkit-release", "forge-release", "cram", "release-website"],
    },
    {
        "id": "analytics",
        "name": "Analytics",
        "line": "Add events and metrics to a product, then build SlopKit Analytics pages from them.",
        "skills": ["analytics-instrument", "analytics-page"],
    },
    {
        "id": "testing",
        "name": "Testing",
        "line": "Write, run and debug end-to-end tests with SlopKit Hunt.",
        "skills": ["hunt"],
    },
    {
        "id": "product",
        "name": "Product",
        "line": "Find what a product still lacks before or after launch, and get a list of prompts that fix it.",
        "skills": [AUDIT] + [f"{AUDIT}-{c}" for c in AUDIT_CATEGORIES],
    },
    {
        "id": "tooling",
        "name": "Tooling",
        "line": "Fix a skill that gave a bad result, get a skill another one needs, keep a session log, and publish a page someone can comment on.",
        "skills": ["refining-skills", "skill-retrieval", "mem", "quickpage"],
    },
]

AUDIT_CATEGORY_SKILLS = {f"{AUDIT}-{c}" for c in AUDIT_CATEGORIES}


def warn(msg: str) -> None:
    print(f"warning: {msg}", file=sys.stderr)


def parse_skill(path: Path) -> dict:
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
    siblings = sorted(
        p.name for p in path.parent.iterdir() if p.is_file() and p.name != "SKILL.md"
    )
    return {
        "name": fields["name"],
        "description": fields["description"],
        "disable_model_invocation": fields.get("disable-model-invocation", "unset"),
        "full": text,
        "siblings": siblings,
    }


def one_line(description: str, limit: int = 170) -> str:
    """First sentence of a description, cut at a clause boundary."""
    first = re.split(r"(?<=[.!?])\s+", description.strip(), maxsplit=1)[0]
    first = first.split("; ")[0]
    head, dash, tail = first.partition(" — ")
    if dash:
        first = f"{head}: {tail}" if len(head) < 45 else head
    first = first.rstrip(".;: ")
    if len(first) > limit:
        cut = first[:limit]
        stops = [cut.rfind(s) for s in (", ", "; ")]
        stop = max(stops)
        first = cut[:stop] if stop > 40 else cut.rsplit(" ", 1)[0]
        first = first.rstrip(",;: ")
    return first + "."


def inline(text: str) -> str:
    """Escape text and render `code` spans."""
    parts = html.escape(text).split("`")
    return "".join(f"<code>{p}</code>" if i % 2 else p for i, p in enumerate(parts))


def audit_covers() -> dict[str, str]:
    """Read the Covers column of the Categories table in product-audit."""
    src = SKILLS_SRC / AUDIT / "SKILL.md"
    covers: dict[str, str] = {}
    if not src.exists():
        return covers
    for line in src.read_text().splitlines():
        m = re.match(r"\|\s*([a-z-]+)\s*\|\s*`(product-audit-[a-z-]+)`\s*\|\s*(.+?)\s*\|\s*$", line)
        if m:
            covers[m.group(2)] = m.group(3)
    return covers


def invocation_label(skill: dict) -> str:
    return "You name it" if skill["disable_model_invocation"] == "true" else "Agent applies"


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


def category_items(skills: dict, covers: dict[str, str], indent: str) -> str:
    rows = []
    for cat in AUDIT_CATEGORIES:
        name = f"{AUDIT}-{cat}"
        cover = covers.get(name)
        if name in skills and not cover:
            cover = one_line(skills[name]["description"]).rstrip(".")
        cover_html = f'<span class="cat-covers">{inline(cover)}</span>' if cover else ""
        if name in skills:
            inner = (
                f'<a href="/skills/{name}/"><code class="cat-name">{cat}</code>{cover_html}</a>'
            )
        else:
            inner = f'<span class="cat-pending"><code class="cat-name">{cat}</code>{cover_html}</span>'
        rows.append(f"{indent}<li>{inner}</li>")
    return "\n".join(rows)


def group_skills(group: dict, skills: dict) -> list[str]:
    return [n for n in group["skills"] if n in skills]


def visible_count(group: dict, skills: dict) -> int:
    return len(group_skills(group, skills))


def count_label(n: int) -> str:
    return f"{n} skill" if n == 1 else f"{n} skills"


def render_home_groups(skills: dict, covers: dict[str, str]) -> str:
    out = []
    for group in GROUPS:
        gid = group["id"]
        cards = []
        for name in group_skills(group, skills):
            if name in AUDIT_CATEGORY_SKILLS:
                continue
            skill = skills[name]
            if name == AUDIT:
                cards.append(
                    f"""          <li class="skill-card skill-card--audit">
            <a class="skill-card-link" href="/skills/{AUDIT}/">
              <code class="skill-name">{AUDIT}</code>
              <span class="skill-line">{inline(one_line(skill["description"]))}</span>
            </a>
            <p class="cat-label" id="audit-categories">{len(AUDIT_CATEGORIES)} audit Categories. The orchestrator runs each one as its own skill. <a href="/skills/{AUDIT}/checks/">See every Check</a>.</p>
            <ol class="cat-list" aria-labelledby="audit-categories">
{category_items(skills, covers, "              ")}
            </ol>
          </li>"""
                )
                continue
            cards.append(
                f"""          <li class="skill-card">
            <a class="skill-card-link" href="/skills/{name}/">
              <code class="skill-name">{name}</code>
              <span class="skill-line">{inline(one_line(skill["description"]))}</span>
            </a>
          </li>"""
            )
        out.append(
            f"""    <section class="group" id="{gid}" aria-labelledby="{gid}-title">
      <header class="group-head">
        <h2 id="{gid}-title">{group["name"]}</h2>
        <p class="group-count">{count_label(visible_count(group, skills))}</p>
        <p class="group-line">{html.escape(group["line"])}</p>
      </header>
      <ul class="skill-grid" role="list">
{chr(10).join(cards)}
      </ul>
    </section>"""
        )
    return "\n\n".join(out)


def render_group_index(skills: dict, indent: str) -> str:
    rows = []
    for group in GROUPS:
        rows.append(
            f'{indent}<li><a href="#{group["id"]}"><span class="gi-name">{group["name"]}</span>'
            f'<span class="gi-count">{visible_count(group, skills)}</span></a></li>'
        )
    return "\n".join(rows)


def checks_callout(skills: dict) -> str:
    if AUDIT not in skills:
        return ""
    cats = [c for c in AUDIT_CATEGORIES if f"{AUDIT}-{c}" in skills]
    total = sum(len(audit_checks(f"{AUDIT}-{c}")) for c in cats)
    return f"""      <section class="checks-callout" aria-labelledby="checks-callout-title">
        <div>
          <h2 id="checks-callout-title">All {total} product audit Checks</h2>
          <p>Every Check the {len(cats)} <code>{AUDIT}</code> Categories run, from robots.txt to cancel flows, as one checklist you can tick off by hand.</p>
        </div>
        <a class="vk-btn" href="/skills/{AUDIT}/checks/">Open the checklist</a>
      </section>"""


def render_index(skills: dict, covers: dict[str, str]) -> str:
    sections = []
    for group in GROUPS:
        gid = group["id"]
        rows = []
        for name in group_skills(group, skills):
            skill = skills[name]
            sub = " ref-row--sub" if name in AUDIT_CATEGORY_SKILLS else ""
            rows.append(
                f"""          <li class="ref-row{sub}">
            <a href="/skills/{name}/">
              <code class="skill-name">{name}</code>
              <span class="skill-line">{inline(one_line(skill["description"]))}</span>
              <span class="ref-mode">{invocation_label(skill)}</span>
            </a>
          </li>"""
            )
        missing = [n for n in group["skills"] if n not in skills]
        if missing:
            names = ", ".join(f"<code>{html.escape(n)}</code>" for n in missing)
            rows.append(f'          <li class="ref-row ref-row--note">Not published yet: {names}.</li>')
        sections.append(
            f"""      <section class="ref-group" id="{gid}" aria-labelledby="{gid}-title">
        <div class="ref-group-head">
          <h2 id="{gid}-title">{group["name"]}</h2>
          <span class="group-count">{count_label(visible_count(group, skills))}</span>
        </div>
        <p class="group-line">{html.escape(group["line"])}</p>
{checks_callout(skills) if AUDIT in group["skills"] else ""}
        <ul class="ref-list" role="list">
{chr(10).join(rows)}
        </ul>
      </section>"""
        )
    side = "\n".join(
        f'      <a href="#{g["id"]}">{g["name"]} <span class="side-count">{visible_count(g, skills)}</span></a>'
        for g in GROUPS
    )
    body = f"""  <main class="page start-layout">
    <nav class="side-nav" aria-label="Skill groups">
{side}
    </nav>

    <article class="docs-body">
      <h1>Skills</h1>
      <p class="prose-wide">{len(skills)} skills in six skill groups. Each page has the skill's synopsis, its front matter, and the full <code>SKILL.md</code>.</p>
{chr(10).join(sections)}
    </article>
  </main>

  <div class="page">
{FOOTER}  </div>
"""
    return page_shell(
        title="Skills. SlopKit Skills",
        description="Reference for each skill in the SlopKit Skills pack, grouped by what it is for, with the full SKILL.md.",
        url="https://skills.slopkit.dev/skills/",
        current="skills",
        body=body,
    )


def group_of(name: str) -> dict:
    for group in GROUPS:
        if name in group["skills"]:
            return group
    raise SystemExit(f"skill not in any group: {name}")


def render_skill(skill: dict, skills: dict) -> str:
    name = skill["name"]
    description = skill["description"]
    disable = skill["disable_model_invocation"]
    group = group_of(name)
    if disable == "unset":
        invocation = (
            "The agent applies this skill when the task matches its description. "
            "<code>disable-model-invocation</code> is unset."
        )
        disable_html = "unset"
    elif name == "write-tech-core":
        invocation = (
            "Shared rules for the write-tech family. Each focused write-tech skill reads this file first. "
            f"<code>disable-model-invocation</code> is <code>{html.escape(disable)}</code>."
        )
        disable_html = f"<code>{html.escape(disable)}</code>"
    else:
        invocation = (
            "You name this skill when you want the agent to apply it. "
            f"<code>disable-model-invocation</code> is <code>{html.escape(disable)}</code>."
        )
        disable_html = f"<code>{html.escape(disable)}</code>"

    crumbs = [
        '<a href="/skills/">Skills</a>',
        f'<a href="/skills/#{group["id"]}">{group["name"]}</a>',
    ]
    if name in AUDIT_CATEGORY_SKILLS:
        crumbs.append(f'<a href="/skills/{AUDIT}/"><code>{AUDIT}</code></a>')
    crumb_html = "".join(f"<li>{c}</li>" for c in crumbs)

    extra_nav = ""
    extra = ""
    if name == AUDIT:
        extra_nav += '\n      <a href="#categories">Categories</a>\n      <a href="/skills/product-audit/checks/">All Checks</a>'
        extra += f"""
      <h2 id="categories">Categories</h2>
      <p>Each audit Category is its own skill. The orchestrator dispatches all {len(AUDIT_CATEGORIES)}. <a href="/skills/{AUDIT}/checks/">See every Check as one checklist</a>.</p>
      <ol class="cat-list cat-list--page">
{category_items(skills, audit_covers(), "        ")}
      </ol>
"""
    if name in AUDIT_CATEGORY_SKILLS:
        cat = name.removeprefix(f"{AUDIT}-")
        n = len(audit_checks(name))
        extra_nav += f'\n      <a href="/skills/{AUDIT}/checks/#{cat}">Checks <span class="side-count">{n}</span></a>'
        extra += f"""
      <h2 id="checks">Checks</h2>
      <p>This Category runs {n} Checks. <a href="/skills/{AUDIT}/checks/#{cat}">Tick them off on the checklist page</a>, which lists every Check of all {len(AUDIT_CATEGORIES)} Categories.</p>
"""
    if skill["siblings"]:
        extra_nav += '\n      <a href="#files">Files</a>'
        files = "\n".join(
            f'        <li><a href="{SOURCE_URL}/{name}/{html.escape(f)}" rel="noopener noreferrer"><code>{html.escape(f)}</code></a></li>'
            for f in skill["siblings"]
        )
        extra += f"""
      <h2 id="files">Files</h2>
      <p>The skill folder also has these files. The agent reads them when <code>SKILL.md</code> points to them.</p>
      <ul class="file-list">
{files}
      </ul>
"""

    related = [n for n in group_skills(group, skills) if n != name]
    if related:
        related_html = "\n".join(
            f'        <li><a href="/skills/{n}/"><code>{n}</code></a><span>{inline(one_line(skills[n]["description"]))}</span></li>'
            for n in related
        )
        related_block = f"""
      <h2 id="related">Also in {group["name"]}</h2>
      <ul class="related-list">
{related_html}
      </ul>
"""
        related_nav = '\n      <a href="#related">Related</a>'
    else:
        related_block = f"""
      <h2 id="related">Other skill groups</h2>
      <p>{group["name"]} has one skill. The <a href="/skills/">skill index</a> lists the other groups.</p>
"""
        related_nav = '\n      <a href="#related">Related</a>'

    body = f"""  <main class="page start-layout">
    <nav class="side-nav" aria-label="On this page">
      <a href="#synopsis">Synopsis</a>
      <a href="#front-matter">Front matter</a>{extra_nav}
      <a href="#full-contents">Full contents</a>{related_nav}
    </nav>

    <article class="docs-body">
      <nav class="crumbs" aria-label="Breadcrumb"><ol>{crumb_html}</ol></nav>
      <h1><code>{html.escape(name)}</code></h1>
      <p class="prose-wide">{inline(description)}</p>

      <h2 id="synopsis">Synopsis</h2>
      <p>{invocation}</p>
      <p>Skill group: <a href="/skills/#{group["id"]}">{group["name"]}</a>. Source file: <code>skills/{html.escape(name)}/SKILL.md</code>.</p>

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
{extra}
      <h2 id="full-contents">Full contents</h2>
      <pre class="skill-source"><code>{html.escape(skill["full"])}</code></pre>
{related_block}    </article>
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


def audit_checks(name: str) -> list[dict]:
    """Rows of the Checklist table in one audit Category skill, minus retired ones."""
    src = SKILLS_SRC / name / "SKILL.md"
    rows = []
    for line in src.read_text().splitlines():
        if not re.match(r"\|\s*[a-z-]+-\d+\s*\|", line):
            continue
        cells = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", line.strip())[1:-1]]
        if len(cells) != 4:
            raise SystemExit(f"bad Checklist row in {src}: {line}")
        cid, check, applies, verify = cells
        if check.startswith("Retired"):
            continue
        rows.append({"id": cid, "check": check, "applies": applies, "verify": verify})
    if not rows:
        raise SystemExit(f"no Checklist rows in {src}")
    return rows


CHECKS_SCRIPT = """  <script>
    (() => {
      const KEY = "product-audit-checks";
      const boxes = [...document.querySelectorAll(".check input[type=checkbox]")];
      let saved = {};
      try { saved = JSON.parse(localStorage.getItem(KEY) || "{}") || {}; } catch {}
      const save = () => {
        const ticked = {};
        boxes.forEach((b) => { if (b.checked) ticked[b.value] = 1; });
        try { localStorage.setItem(KEY, JSON.stringify(ticked)); } catch {}
      };
      const count = () => {
        document.querySelectorAll("[data-progress]").forEach((el) => {
          const scope = el.dataset.progress ? document.getElementById(el.dataset.progress) : document;
          const all = scope.querySelectorAll(".check input[type=checkbox]");
          const done = [...all].filter((b) => b.checked).length;
          el.textContent = `${done} of ${all.length}`;
        });
      };
      boxes.forEach((b) => {
        if (saved[b.value]) b.checked = true;
        b.addEventListener("change", () => { save(); count(); });
      });
      const hide = document.getElementById("hide-ticked");
      hide.addEventListener("change", () => {
        document.body.classList.toggle("hide-ticked", hide.checked);
      });
      document.getElementById("clear-ticks").addEventListener("click", () => {
        boxes.forEach((b) => { b.checked = false; });
        save(); count();
      });
      document.querySelector(".checks-tools").hidden = false;
      count();
    })();
  </script>
"""


def render_checks(skills: dict, covers: dict[str, str]) -> tuple[str, int]:
    sections = []
    side = []
    total = 0
    for cat in AUDIT_CATEGORIES:
        name = f"{AUDIT}-{cat}"
        if name not in skills:
            continue
        rows = audit_checks(name)
        total += len(rows)
        cover = covers.get(name) or one_line(skills[name]["description"]).rstrip(".")
        side.append(
            f'      <a href="#{cat}"><span>{cat}</span><span class="side-count">{len(rows)}</span></a>'
        )
        items = "\n".join(
            f"""          <li class="check">
            <input type="checkbox" id="c-{r["id"]}" value="{r["id"]}">
            <label for="c-{r["id"]}"><code class="check-id">{r["id"]}</code> <span class="check-text">{inline(r["check"])}</span></label>
            <dl class="check-meta">
              <dt>Applies to</dt><dd>{inline(r["applies"])}</dd>
              <dt>How to verify</dt><dd>{inline(r["verify"])}</dd>
            </dl>
          </li>"""
            for r in rows
        )
        sections.append(f"""      <section class="check-group" id="{cat}" aria-labelledby="{cat}-h">
        <div class="check-group-head">
          <h2 id="{cat}-h"><code>{cat}</code></h2>
          <span class="check-progress" data-progress="{cat}">{len(rows)} Checks</span>
        </div>
        <p>{inline(cover)}. Skill: <a href="/skills/{name}/"><code>{name}</code></a>.</p>
        <ol class="check-list">
{items}
        </ol>
      </section>""")

    side_html = "\n".join(side)
    body = f"""  <main class="page start-layout">
    <nav class="side-nav" aria-label="Categories">
{side_html}
    </nav>

    <article class="docs-body checks-body">
      <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/skills/">Skills</a></li><li><a href="/skills/{AUDIT}/"><code>{AUDIT}</code></a></li></ol></nav>
      <h1>Product audit Checks</h1>
      <p class="prose-wide">Every Check the {len(AUDIT_CATEGORIES)} audit Categories run, {total} in all, read from each Category's <code>SKILL.md</code>. A Run marks each one pass, fail, not applicable, or unknown, then looks past the list for extra Findings.</p>
      <p class="prose-wide">Use it as a checklist by hand: tick what your product already does. Ticks stay in this browser only.</p>
      <div class="checks-tools" hidden>
        <span class="check-progress check-progress--all" data-progress="" aria-live="polite">0 of {total}</span>
        <label class="hide-toggle"><input type="checkbox" id="hide-ticked"> Hide ticked</label>
        <button type="button" class="vk-btn vk-btn--secondary" id="clear-ticks">Clear ticks</button>
      </div>
{chr(10).join(sections)}
    </article>
  </main>

  <div class="page">
{FOOTER}  </div>
"""
    page = page_shell(
        title=f"Product audit Checks. SlopKit Skills",
        description=f"All {total} Checks the product-audit skill runs across {len(AUDIT_CATEGORIES)} Categories: SEO, agent readiness, positioning, docs, community, launch, analytics, trust and legal, release, supply chain, accessibility, performance, and activation.",
        url=f"https://skills.slopkit.dev/skills/{AUDIT}/checks/",
        current="skills",
        body=body,
    )
    return page.replace("</body>", CHECKS_SCRIPT + "</body>", 1), total


def replace_block(path: Path, marker: str, content: str) -> None:
    text = path.read_text()
    pattern = re.compile(rf"(<!-- {marker}:start -->).*?\n([ \t]*<!-- {marker}:end -->)", re.S)
    if not pattern.search(text):
        raise SystemExit(f"missing <!-- {marker}:start/end --> in {path}")
    path.write_text(pattern.sub(lambda m: f"{m.group(1)}\n{content}\n{m.group(2)}", text))


def main() -> None:
    skills: dict[str, dict] = {}
    for group in GROUPS:
        for name in group["skills"]:
            src = SKILLS_SRC / name / "SKILL.md"
            if not src.exists():
                warn(f"skipping {name}: {src.relative_to(ROOT)} does not exist")
                continue
            skill = parse_skill(src)
            if skill["name"] != name:
                raise SystemExit(f"name mismatch: dir {name} yaml {skill['name']}")
            skills[name] = skill

    grouped = {n for g in GROUPS for n in g["skills"]}
    for path in sorted(SKILLS_SRC.glob("*/SKILL.md")):
        if path.parent.name not in grouped:
            warn(f"{path.parent.name} is not in any skill group; add it to GROUPS")

    covers = audit_covers()
    count = len(skills)

    index_dir = OUT / "skills"
    index_dir.mkdir(parents=True, exist_ok=True)
    (index_dir / "index.html").write_text(render_index(skills, covers))

    for skill in skills.values():
        dest = OUT / "skills" / skill["name"]
        dest.mkdir(parents=True, exist_ok=True)
        (dest / "index.html").write_text(render_skill(skill, skills))
        print(f"wrote {dest / 'index.html'}")

    if AUDIT in skills:
        checks_page, total = render_checks(skills, covers)
        dest = OUT / "skills" / AUDIT / "checks"
        dest.mkdir(parents=True, exist_ok=True)
        (dest / "index.html").write_text(checks_page)
        print(f"wrote {dest / 'index.html'} ({total} Checks)")

    home = OUT / "index.html"
    replace_block(home, "groups", render_home_groups(skills, covers))
    replace_block(home, "group-index", render_group_index(skills, "          "))
    replace_block(home, "count", f"        <p class=\"hero-count\">{count} skills in six skill groups</p>")
    print(f"wrote {home}")

    start = OUT / "start" / "index.html"
    tree = sorted(skills)
    lines = [".agents/skills"] + [
        ("└── " if i == len(tree) - 1 else "├── ") + n for i, n in enumerate(tree)
    ]
    replace_block(start, "tree", "      <pre>" + "\n".join(lines) + "</pre>")
    replace_block(
        start, "found", f"      <pre>Found {count} skills\nInstalled {count} skills</pre>"
    )
    print(f"wrote {start}")


if __name__ == "__main__":
    main()
