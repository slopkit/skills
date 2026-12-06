HEAD = """<!DOCTYPE html>
<html lang="en" class="no-js" data-vk-theme="dark">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{description}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="SlopKit Skills">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:url" content="{url}">
  <title>{title}</title>
  <link rel="stylesheet" href="https://ui.slopkit.dev/slopkit-ui.css">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500..800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/skills.css?v=10">
  <script src="https://ui.slopkit.dev/core/vk-breakpoints-init.js"></script>
  <script src="https://ui.slopkit.dev/core/vk-theme-boot.js"></script>
  <script type="importmap">
  {{ "imports": {{ "@slopkit/": "https://ui.slopkit.dev/" }} }}
  </script>
  <script type="module">
    import "@slopkit/layout.js";
    import "@slopkit/typography.js";
    import "@slopkit/navigation.js";
    import "@slopkit/forms.js";
  </script>
  <script type="module" src="/site.js"></script>
  <noscript>
    <style>
      vk-navbar:not(:defined) {{
        visibility: visible !important;
        display: block;
      }}
    </style>
  </noscript>
</head>
<body>
"""

NAV = """  <vk-navbar sticky brand-href="/">
    <span slot="brand" class="brand-slot">
      <svg viewBox="0 0 80 80" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
        <rect width="80" height="80" rx="20" fill="url(#skills-nav)"/>
        <rect x="20" y="18" width="28" height="40" rx="4" fill="#fff" fill-opacity="0.4"/>
        <rect x="26" y="22" width="32" height="42" rx="4" fill="#fff" fill-opacity="0.96"/>
        <path d="M34 34h16M34 42h16M34 50h10" stroke="#e11d48" stroke-width="2.2" stroke-linecap="round"/>
        <defs>
          <linearGradient id="skills-nav" x1="12" y1="10" x2="68" y2="70" gradientUnits="userSpaceOnUse">
            <stop stop-color="#e11d48"/>
            <stop offset="1" stop-color="#9f1239"/>
          </linearGradient>
        </defs>
      </svg>
      Skills
    </span>
    <a class="nav-link" href="/start/"{start_current}>Getting started</a>
    <a class="nav-link" href="/skills/"{skills_current}>Skills</a>
    <a class="nav-link" href="https://gitlab.techtailors.net/slopkit/skills" rel="noopener noreferrer" target="_blank">GitLab</a>
    <a class="nav-link" href="https://slopkit.dev/">Hub</a>
  </vk-navbar>
"""

FOOTER = """    <footer class="site-footer">
      <span>SlopKit Skills</span>
      <nav class="footer-links" aria-label="Related links">
        <a href="https://slopkit.dev/">Hub</a>
        <a href="https://clown.slopkit.dev/">Clown</a>
        <a href="https://roast.slopkit.dev/">Roast</a>
        <a href="https://hurl.slopkit.dev/">Hurl</a>
        <a href="https://agency.slopkit.dev/">Agency</a>
        <a href="https://rig.slopkit.dev/">Rig</a>
        <a href="https://gitlab.techtailors.net/slopkit/skills" rel="noopener noreferrer" target="_blank">GitLab</a>
      </nav>
    </footer>
"""

TAIL = """  <script src=\"https://analytics.slopkit.dev/sdk.js\"></script>
  <script>slopkit.init(\"sk_6740c26539eaf391f80516df050c67942dfa337077a076b1\");</script>
</body>
</html>
"""
