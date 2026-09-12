{
  app = {
    name = "slopkit-skills";
    type = "static";
    domain = "skills.slopkit.dev";

    resources = {
      cpu = "100m";
      memory = "128Mi";
    };

    replicas = 1;

    staticPaths = [
      "index.html"
      "skills.css"
      "site.js"
      "start/index.html"
      "skills/index.html"
      "skills/write-tech-core/index.html"
      "skills/write-tech-blog-post/index.html"
      "skills/write-tech-getting-started/index.html"
      "skills/write-tech-how-to/index.html"
      "skills/write-tech-reference/index.html"
      "skills/write-tech-readme/index.html"
      "skills/write-tech-pr-comment/index.html"
      "skills/write-tech-pr-description/index.html"
      "skills/write-tech-commit-message/index.html"
      "skills/refining-skills/index.html"
    ];
  };
}
