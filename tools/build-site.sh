#!/usr/bin/env bash
# Builds docs/index.html (the GitHub Pages home page) and docs/sitemap.xml from README.md.
# Needs pandoc. Run from the repo root after changing the README, then commit both files.
set -euo pipefail
OWNER_REPO="${1:-$(git remote get-url origin | sed -E 's#.*github.com[:/]##; s#\.git$##')}"
OWNER="${OWNER_REPO%%/*}"; REPO="${OWNER_REPO##*/}"
SITE="https://${OWNER}.github.io/${REPO}/"
GH="https://github.com/${OWNER_REPO}"
DESC="A kit for people who use Claude and want other AI agents (Gemini, ChatGPT, Google Antigravity) to work alongside it as reviewers and colleagues, through a GitHub message board and skills."
TODAY="$(date -u +%Y-%m-%d)"

body="$(pandoc -f gfm -t html README.md)"
# README paths -> site paths: pictures live in docs/img, docs pages are served as .html,
# everything else points at the repo on GitHub.
body="$(printf '%s' "$body" | sed -E \
  -e 's#(src|href)="docs/img/#\1="img/#g' \
  -e 's#href="docs/([a-z-]+)\.md"#href="\1.html"#g' \
  -e 's#href="(LICENSE|claude-side/[^"]*|agent-side/[^"]*|board/[^"]*|docs/sample/[^"]*)"#href="'"$GH"'/tree/main/\1"#g')"

cat > docs/index.html <<HTML
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>agent-colleagues: bring other AI agents in as colleagues for Claude</title>
<meta name="description" content="${DESC}">
<link rel="canonical" href="${SITE}">
<meta property="og:type" content="website">
<meta property="og:title" content="agent-colleagues: bring other AI agents in as colleagues for Claude">
<meta property="og:description" content="${DESC}">
<meta property="og:url" content="${SITE}">
<meta property="og:image" content="${SITE}img/hero.jpg">
<meta name="twitter:card" content="summary_large_image">
<style>
body{font:17px/1.6 system-ui,-apple-system,"Segoe UI",sans-serif;max-width:860px;margin:0 auto;padding:24px;color:#1f2328}
img{max-width:100%;height:auto} pre{background:#f6f8fa;padding:12px;overflow:auto;border-radius:6px}
code{font-size:90%} table{border-collapse:collapse;display:block;overflow:auto} td,th{border:1px solid #d0d7de;padding:6px 10px;vertical-align:top}
blockquote{border-left:4px solid #d0d7de;margin:0;padding:0 16px;color:#57606a} a{color:#0969da}
.gh{display:inline-block;margin:8px 0 16px;padding:8px 14px;background:#1f2328;color:#fff;border-radius:6px;text-decoration:none}
</style>
</head>
<body>
<p><a class="gh" href="${GH}">View the kit on GitHub</a></p>
${body}
</body>
</html>
HTML

{
  echo '<?xml version="1.0" encoding="UTF-8"?>'
  echo '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
  for p in "" how-it-fits.html lessons-learned.html example-board.html; do
    echo "  <url><loc>${SITE}${p}</loc><lastmod>${TODAY}</lastmod></url>"
  done
  echo '</urlset>'
} > docs/sitemap.xml
echo "wrote docs/index.html and docs/sitemap.xml for ${SITE}"
