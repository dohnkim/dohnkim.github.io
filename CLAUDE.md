# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

`dohnkim.github.io` — a Korean-language Hugo blog ("NWP & MLWP", Numerical Weather Prediction & Machine Learning Weather Prediction) published to GitHub Pages at https://dhkim.info (`static/CNAME`, `baseURL` in `hugo.yaml`). Since
2026-08-26 the apex is canonical: `www.dhkim.info` is 301'd to it by GitHub Pages and
`blog.dhkim.info` (the original address) by a Cloudflare Redirect Rule that keeps the path. Write
self-links as root-relative paths, never with a host. Content is long-form technical tutorials on ocean/atmosphere models (ROMS, FVCOM, WRF, pyroms) and ML (RNN, PyTorch).

Migrated from Jekyll 3.8.6 + Minimal Mistakes in August 2026 (theme: PaperMod), then restyled onto Blowfish later the same month. The pre-migration tree is reachable at the `jekyll-final` tag.

## Commands

```bash
hugo server -D          # local preview at http://localhost:1313, -D includes drafts
hugo --minify           # build to public/ (gitignored)
hugo new content posts/my-post.md
```

Hugo **extended** v0.165.0 or newer is required (Blowfish needs >= 0.162.0). There is no package manager and no dependency install step — Hugo is a single binary. That is the point of this setup: the previous Jekyll tree died of a 2019-era `Gemfile.lock` that no longer resolved.

Blowfish is a Tailwind theme but ships **pre-compiled** CSS (`themes/blowfish/assets/css/compiled/main.css`). npm is needed only to rebuild Tailwind itself, which this repo never does. Do not introduce that step.

`hugo server` renders from memory, but if it is running while you `hugo --minify`, it will interleave its own output into `public/` — unminified, `localhost`-based, and **with drafts** if it was started `-D`. Stop the server before any verification build. Kill it **by PID** (`pgrep -a hugo` then `kill <pid>`): `pkill -f 'hugo server'` matches the shell running the pkill itself, kills that instead, and leaves the server alive while looking like it worked. Then confirm with `grep -rl livereload public` (must be 0) — a more reliable tell than the baseURL, since the injected `livereload.js` tag only ever comes from the server.

Clone with `--recurse-submodules`, or run `git submodule update --init` — the theme is a submodule.

Deployment: pushing to `master` runs `.github/workflows/hugo.yml`, which builds and publishes to GitHub Pages. The repo's Pages source must stay set to "GitHub Actions".

## Architecture

**Theme is a submodule, not vendored.** Blowfish lives in `themes/blowfish` as a git submodule (branch `main`), so it has an upgrade path (`git submodule update --remote`). Do not edit files inside `themes/` — override by mirroring the path at project level, which Hugo layers on top. Note Blowfish uses the **legacy** layout convention (`layouts/partials/`, `layouts/_default/`), not the `layouts/_partials/` form.

**The visual layer is three project files, none of which touch the theme.** Blowfish's `layouts/partials/head.html` concatenates, in order: `assets/css/schemes/<colorScheme>.css` → the theme's compiled CSS → `assets/css/custom.css`. So:

- `assets/css/schemes/nwp.css` — the palette. Values are **comma-separated RGB triples**, not hex, because the theme feeds them into `rgb(var(--color-x) / <alpha>)`. neutral = deepened slate, primary = cyan, secondary = teal.
- `assets/css/custom.css` — loaded last, wins everything. Holds the Pretendard `@font-face` block, Korean typography, the legacy-markup fixes, and the header override.
- `assets/img/logo.png` — 256px square crop of `static/images/dhkim_bw.jpeg` (which is a 1080×1305 portrait; used raw it renders as a sliver).

**Blowfish ships its own `config/_default/`, which Hugo merges into the site config.** That is why `hugo.yaml` must declare `languages.ko` explicitly and set `disableLanguages: ["en"]` — without it the theme's `languages.en.toml` builds a second, English site. The theme's config also injects `category`/`author`/`series` taxonomies, which the project-level `taxonomies` key overrides.

**Korean typography is not the theme's default.** Blowfish's Tailwind stack is Latin-only, so Hangul fell through to a per-OS fallback and looked different on every OS. `custom.css` overrides `--font-sans`/`--font-mono` and sets `word-break: keep-all` (Hangul must wrap on word boundaries) with `line-height: 1.85`.

**Pretendard is self-hosted, in 92 pieces.** `static/fonts/pretendard/woff2-dynamic-subset/` holds the v1.3.9 dynamic subset; the matching `@font-face` rules live at the top of `custom.css` with URLs rewritten to `/fonts/pretendard/…`. The set is 3.1 MB on disk but `unicode-range` means a page pulls only ~50 KB. There is deliberately **no font CDN** — same reasoning as the dead `cdn.mathjax.org` this repo already got burned by.

**Two Tailwind-preflight regressions are patched in `custom.css`; do not delete them.** Preflight sets `img { display: block }`, which makes the 22 legacy `<center>` blocks left-align their images instead of centering. And the theme's `fixed-fill-blur` header is tinted `bg-primary-200/80` — with cyan as primary that is a bright wash in light mode, and it is transparent enough that body text stays legible through it while scrolling. Both are overridden.

**`markup.goldmark.renderer.unsafe: true` in `hugo.yaml` is load-bearing.** The posts contain 220+ hand-written HTML tags mixed into Markdown — 22 `<center>`, 127 `<br>`, 23 `<img>`, 2 YouTube `<iframe>`, 8 `<table>`, and the 38 `<figure>` blocks of the three reprinted papers. With `unsafe` off, Goldmark strips all of it and the build still succeeds, so the failure is silent. Any change to markup config must be checked by counting rendered tags in `public/`, not by watching for build errors.

**Math is server-side, and `$` is deliberately not a delimiter.** `layouts/_markup/render-passthrough.html` pipes passthrough spans through `transform.ToMath` with `output: mathml`, so pages ship rendered MathML with no runtime JS and no CDN (the old setup loaded MathJax v2 from the long-dead `cdn.mathjax.org`). Only `\(…\)`, `\[…\]` and `$$…$$` are configured as delimiters. `$…$` is intentionally excluded: `WRF_Tutor`, `pyroms`, `ROMS_Tutor` and `N3nino` contain 56 bare `$VAR` shell variables that would be swallowed as math. The only real math in the corpus is 9 spans in `content/posts/MMdata.md`. If you enable `$`, you will silently corrupt four tutorials.

**Three posts are reprinted journal papers**, converted by `tools/jats2md.py` (JATS XML) and
`tools/opr2md.py` (a JATS-rendered HTML view):

| post | paper | source | licence |
|---|---|---|---|
| `ENSO_WeightedLoss` | Kim et al. (2024), *Frontiers in Marine Science* | `…/xml/nlm` JATS | CC BY 4.0 |
| `PINNs_OperatorLearning` | 김동훈·문일주 (2025), *Ocean and Polar Research* | `e-opr.org/articles/xml/<key>/` HTML | CC BY-NC 4.0 |
| `AI_AGCM` | 김동훈·문일주·조민수 (2025), *대기(Atmosphere)* | `j-komes.or.kr/xml/<id>/<id>.xml` JATS | **none stated** — Ⓒ 한국기상학회 |

Each takes a hand-written MathML→LaTeX map (`tools/jats/*-math.json`), and
`tools/jats/rebuild-<Slug>.sh` regenerates one post's body from "## Abstract" down, leaving the
hand-written front matter and citation notice alone.

A fourth reprint, `OceanData_AX` — 김동훈·문일주 (2026), 국립해양조사원 「해양관측 뉴스레터」
2026년 2분기 17–20쪽 — was converted **by hand**, not by these tools: the newsletter has no JATS,
only a PDF. Its text follows the published PDF; the citation numbers and the reference list, which
the publisher dropped, come from the author's submitted manuscript (`.docx`). The newsletter forbids
reproduction without the agency's prior consent; the author obtained it. Its `~` ranges are written
`\~` (see below).

A fifth, `AI_FoundationModel` — 김동훈·문일주·임서현 (2026), *대기(Atmosphere)* **36**(4), 393–414,
doi:10.14191/Atmos.2026.36.4.393, Ⓒ 한국기상학회 like `AI_AGCM` — was also converted without these
tools, because when it was posted (2026-12) `j-komes.or.kr` had no JATS for 36(4) yet. The
characters come from the published PDF (`pdftotext -bbox-layout`, body = the 211 pt column blocks,
captions = the full-width blocks); spacing, paragraph breaks and sub/superscripts come from the
author's final manuscript (`ATMOS-26-0017_F.docx`) by character alignment, because the PDF carries no
line-end spaces and its justified Korean lines contain spurious letter-spacing gaps (`시 간 표현`).
Where the two disagree the PDF wins: the proofs reworded sentences, added footnote 1, renumbered
`(i)` lists as `1)`, set en dashes as hyphens and ranges as `~`, and reformatted every reference
(abbreviated journals, `and Coauthors`, `———` for a repeated author). Tables 1–2 are the manuscript
tables with those dash changes; the appendix glossary is published in English and was read from the
PDF. Neither source file is in the repo, so the post cannot be rebuilt from it. **Once 36(4) appears
on `j-komes.or.kr`, regenerate it with `jats2md.py`** like `AI_AGCM` and diff against this version.

What is load-bearing:

- **Never scrape the publisher's reading view without checking the formulas.** Frontiers' `/full`
  HTML ships every equation as an **empty `<span>`** and fills it in with JavaScript, so a scrape
  loses all the math while looking like it worked. e-opr.org is the opposite: its
  `/articles/xml/<key>/` route is HTML, not XML, but it is server-rendered and *does* carry
  MathML. KoreaScience (where the `Atmos` DOI resolves) has only a PDF; the JATS is on the
  society's typesetting host.
- **Equations go in as LaTeX in `\(…\)` / `\[…\]`, not as raw MathML**, because
  `verify_build.py` check 4 requires delimiter count == rendered `<math>` count.
- **…except inside raw-HTML blocks, where neither works.** Goldmark does not run passthrough
  inside a figcaption or table cell, so `\(…\)` prints literally there, and raw MathML would add
  a `<math>` with no delimiter — both break check 4. For those positions the math map entry must
  be `{"tex": …, "html": …}` and the converter emits the plain-HTML form (`AI_AGCM` Fig. 3's
  *Â*<sub>t</sub>). `jats2md.py` refuses to guess.
- **Square brackets in body text must be escaped as `&#91;`/`&#93;`, never as `\[`/`\]`.** With
  `\[…\]` configured as a math delimiter, escaping the grant number `[RS-2022-00155915, …]` the
  markdown way turned it into a rendered equation — and the counts still matched, so check 4
  passed. Both converters share `esc()` from `jats2md.py`.
- **`\tag{n}` needs `\displaystyle` in front of it.** KaTeX wraps a tagged equation in an
  `mtable`, whose MathML default is `displaystyle="false"`, so fractions and summation limits
  silently shrink to inline size.
- **Stretchy fences cost horizontal space in Chromium.** `\left(`/`\left|` emit
  `<mo fence="true">`, which renders with visible gaps; plain `(`/`|` render tight. Use
  `\left…\right` only where the content is genuinely tall. CSS cannot fix this.
- **Check the text ratio, and strip tags with `</?[a-zA-Z][^>]*>`, not `<[^>]+>`.** The naive
  pattern eats everything between a literal `<=48시간` and the next `>` and reports a 0.86 ratio on
  a faithful conversion. A real conversion lands at ~0.99; anything lower is either genuine loss or
  a known duplication in the source (OPR repeats every DOI in a `<span class="pub-id">`).

Figures live at `static/images/<Slug>/` as webp. For `AI_AGCM` the publisher's web images are only
800 px, so the figures came out of the PDF with `pdfimages -all` (1024–2362 px) and were resized to
1600 px at quality 88; extraction order is Fig. 1–8, confirmed by aspect ratio. `custom.css`
carries six rules for these posts: `mtd` alignment (Chromium centers MathML table columns unless
CSS says otherwise, which mangles `\begin{cases}`); horizontal scroll for wide tables and for wide
`math[display="block"]`; `min-width: max-content` on those tables so they keep their natural width
instead of being squeezed to 36 px per column on a phone; figure centering; table-footnote size.

**Images are shared under `static/images/`, not page bundles.** Every reference is an absolute `/images/<Post>/file.png`. Page bundles were rejected because `content/posts/AJP.md` uses all four images in `static/images/JuNo/`, which belonged to a different post (`JuNo`, since deleted) — co-location would have broken that. **Do not delete `static/images/JuNo/` just because no post is named JuNo.** Absolute paths also survive permalink changes — the old Jekyll `../assets/images/…` relative scheme was tied to URL depth and broke whenever nesting changed.

**URLs carry dates, with the old flat URLs preserved as aliases.** `permalinks.posts: /:year/:month/:slug/` gives `/2019/12/AJP/`. Each post carries `aliases: ["/AJP/"]` so the Jekyll-era URL still resolves via a generated meta-refresh page; GitHub Pages cannot issue server-side 301s. `disablePathToLower: true` keeps the mixed-case slugs (`RNN_Nino34`, `WRF_Tutor`) that the old site used — dropping it silently changes every URL and orphans the aliases.

**Drafts are front matter, not a directory.** Jekyll kept byte-identical copies of every post in both `_drafts/` and `_posts/`; that duplication is gone. Unpublished work lives in `content/posts/` with `draft: true`. **There are currently none** — every post in the repo is published.

**Search is the theme's built-in Fuse.js index**, fed by `outputs.home: [HTML, RSS, JSON]` and `params.enableSearch`. There is no `/search/` page — Blowfish puts search behind the header icon and `Ctrl/⌘-K`. Deliberately not Pagefind: Pagefind indexes CJK better, but it would reintroduce an npm step into CI, and re-adding a package manager is exactly the failure mode this migration removed.

**There is no archive page; `/posts/` is the archive.** `content/posts/_index.md` sets `list.groupByYear`, and carries `aliases: ["/archives/", "/year-archive/"]` so both the Hugo-era and Jekyll-era archive URLs still resolve.

**Every post carries a hand-written `summary`.** The list cards have no cover images (most assets are small 2019 screenshots and three published posts have none at all), so the summary is the card. Hugo's auto-summary is not acceptable here: it truncates mid-sentence and strips markup into run-on Korean. `description` is set to the same text for metadata.

**Tags are Korean topics plus original-spelling proper nouns.** Four topic tags do the grouping — `수치모델` (5), `딥러닝` (3), `자료형식` (2), `개발환경` — and technology tags keep their own casing (`PyTorch`, `pyroms`, `NetCDF`, `TensorFlow`, `FVCOM`). This needs `capitalizeListTitles: false`; with Hugo's default those render as `Pytorch`, `Pyroms`, `Netcdf`. Note `disablePathToLower: true` also applies to terms, so tag URLs keep their case (`/tags/PyTorch/`) and two spellings of one word do **not** merge — that is how the old tree ended up with both `/tags/netcdf/` and `/tags/netCDF/`.

**Tistory import lives in `content/posts/tistory/` — 54 posts, all published.** 279 posts came out
of the official backup, 180 survived triage and were imported as drafts, and the author picked 54;
the other 126 were deleted (they are in git history, and `tools/tistory/` can regenerate any of them
from the backup zip). They are a subdirectory of `posts/` with no `_index.md`, so the section is
still `posts` and URLs/`mainSections` are unaffected. Their images are namespaced at `static/images/tistory/<tistory-id>/` — **the
`/images/<Slug>/` convention above applies only to the 16 original posts**; imported slugs are Korean
and may be renamed when the author publishes them, which would orphan slug-named image dirs.
Every imported post carries `aliases: ["/<id>/", "/entry/<slug>/"]`, and they are live: `www.dhkim.info`
used to be the Tistory blog and now redirects here, so old Tistory URLs land on the imported post. The importer is
`tools/tistory/` (parse → triage → convert → assemble) and is re-runnable; `tools/tistory/tagmap.json`
is the hand-written category→tag map — never merge Tistory's raw tags, they would take `/tags/` from
22 terms to ~160 and `disablePathToLower` keeps `AGCM`/`AGCMs` apart.

**The corpus contains zero `<pre>`, which makes one check free.** Any indented code block in
`content/posts/tistory/` is an accident of `&nbsp;` runs, so
`grep -rnE '^( {4,}|\t)\S' content/posts/tistory/*.md` must return nothing. Related: 15 imported
install guides carry `needs_review: "codeblocks"` because their shell commands are plain text —
auto-fencing them was rejected, since a wrong fence renders as a perfectly normal code block and
nobody notices.

**Syntax highlighting is class-based (`markup.highlight.noClasses: false`).** Blowfish ships `assets/css/components/chroma.css`, so code blocks follow the light/dark toggle. The old PaperMod setup inlined `github-dark`, which meant code stayed black in light mode.

## Verifying content changes

**`python3 tools/verify_build.py` does all of this, and CI runs it between the build and the Pages
upload — a failure blocks the deploy.** Run it locally the same way after any markup, theme, or
bulk-content change. It derives every expectation from the source rather than hard-coding counts, so
it keeps working as posts are added or published. It checks: dev-server contamination, leaked
drafts, raw-HTML tags surviving per file, passthrough-delimiter count vs `<math>` count per file,
every `/images/…` reference resolving, every internal `/YYYY/MM/slug/` link resolving, every alias
emitting a redirect, no Tistory CDN URLs left, and code-fence count vs rendered `<pre>` count in the
imported posts. Unreferenced images are a warning, not a failure.

Verified to actually catch: `unsafe: false` (raw HTML stripped), building with `-D` (drafts leaked),
a missing image file, and a deleted alias page. Adding `$` as a math delimiter is caught earlier
still — `layouts/_markup/render-passthrough.html` calls `errorf`, so the build itself dies.

Build failures are not the risk here; silent content loss is. After touching markup config, the theme, or bulk-editing posts:

- Compare raw-tag counts between `content/posts/*.md` and `public/**/*.html` (`<center>`, `<iframe>`, `<br>`, `<table>`).
- Resolve every `src="/images/…"` in `public/` against the filesystem — should be 75 refs, 0 missing.
- `grep -c '<math'` should be 9 in `public/2019/01/MMdata/index.html`, 12 in
  `public/2024/02/ENSO_WeightedLoss/index.html`, 6 in
  `public/2025/03/PINNs_OperatorLearning/index.html`, and **0** in every other post.
- Confirm all ten legacy post aliases (`public/<Slug>/index.html`) plus `/archives/` and `/year-archive/` still emit a redirect.
- `grep -o 'class=chroma' | wc -l` should equal the `<pre` count (52 / 52) — a mismatch means a lexer or the chroma CSS went missing.
- **Build drafts into a scratch dir, never `public/`**: `hugo -D --printPathWarnings -d work/verify/`.
  Grep that log for `duplicate target path` (two posts with the same title produce the same
  `/entry/` alias and Hugo silently keeps one) and for `math render failed`.
- `content/posts/tistory/` should be 54 files and there should be no drafts anywhere in `content/`.
- Baselines: **165 pages, 166 aliases, 160 image files, 0 unreferenced images**.
  The sixteen original posts carry `<center>` 22, `<br>` 128, `<iframe>` 2, `<table>` 14,
  `<figure>` 53, `<math>` 27 — check those against the originals only, not the whole tree, since
  imported posts add their own. Of those, the three reprinted papers account for `<figure>` 38
  (15 + 14 + 9), `<table>` 7 (4 + 2 + 1) — `OceanData_AX` adds `<figure>` 4 and `<table>` 3, and `AI_FoundationModel` `<figure>` 11, `<table>` 3 and `<br>` 1, on top — and `<math>` 18 (12 + 6 + 0 — the Atmosphere paper's one
  formula sits in a figure caption and is rendered as plain HTML, see below).
- Compare each converted post's plain-text length against its backup HTML's; below ~0.97 means the
  parser ate something. This is the only check that catches silent body loss in the 190 posts of
  broken 2004-era markup.
- `grep -rl livereload public` must be 0 — that means a `hugo server -D` was running during the build.
- `--minify` strips attribute quotes, so verification patterns must tolerate both: `src="?/images/[^" >]*`, not `src="/images/…"`.

Note `zsh` is the shell here and does not word-split unquoted variables, so `for x in $LIST` iterates once over the whole string. Use explicit literals or arrays in verification loops.

## Known issues

- **Two `~` in one paragraph render as strikethrough.** Goldmark's strikethrough extension
  accepts a single tilde, so `0~5일과 5~10일` becomes `0<del>5일과 5</del>10일`. Write ranges as `\~`
  in Markdown and `&#126;` inside raw-HTML blocks. `jats2md.py`'s `esc()` now escapes `~`, and
  `AI_AGCM`/`RNN_Wind` are fixed. The one `<del>` left in `public/` is intentional: `pyroms`'s heading
  `2. 삭제: ~~natgrid 설치~~` marks a step that was dropped.
- `static/images/` has **no unreferenced files** — the three long-standing orphans and the ones
  left by the deleted drafts were removed. The logo's source photo moved to `assets/img/dhkim_bw.jpeg`
  (assets are not published unless a template processes them); `assets/img/logo.png` is the 256px
  square crop the site actually uses.
- **CI does a shallow checkout on purpose.** `.git` is ~650 MB and the theme submodule another
  ~120 MB; `fetch-depth: 0` downloaded all of it every run and used none of it. `enableGitInfo` is
  not set, so `.GitInfo` is nil and the `.Lastmod` the theme puts in sitemap/RSS comes from each
  post's front-matter `date`. If you ever turn `enableGitInfo` on, restore `fetch-depth: 0` in the
  same commit or every `lastmod` silently becomes the build date.
- The repo has **no LICENSE file**. The old root `LICENSE` (MIT, Michael Rose) covered the removed Minimal Mistakes theme, not the author's posts, and was deleted with the rest of the Jekyll tree. Add one if the posts should carry an explicit license.
- `content/about.md` is built from the Tistory profile notice (`/notice/70`), which was written in 2007; the later career was supplied by the author. The current affiliation is **제주대학교 태풍연구센터 부센터장 / 학술연구교수** (since 2023), which the author's bio box in the 2026 Q2 「해양관측 뉴스레터」 (see `OceanData_AX`) also states.
