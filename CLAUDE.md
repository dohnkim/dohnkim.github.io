# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

`dohnkim.github.io` — a Korean-language Hugo blog ("NWP & NNN", Numerical Weather Prediction & Nature Neural Network) published to GitHub Pages at https://blog.dhkim.info (`static/CNAME`). Content is long-form technical tutorials on ocean/atmosphere models (ROMS, FVCOM, WRF, pyroms) and ML (RNN, PyTorch).

Migrated from Jekyll 3.8.6 + Minimal Mistakes in August 2026. The pre-migration tree is reachable at the `jekyll-final` tag.

## Commands

```bash
hugo server -D          # local preview at http://localhost:1313, -D includes drafts
hugo --minify           # build to public/ (gitignored)
hugo new content posts/my-post.md
```

Hugo **extended** v0.165.0 or newer is required (PaperMod needs >= 0.146.0). There is no package manager and no dependency install step — Hugo is a single binary. That is the point of this setup: the previous Jekyll tree died of a 2019-era `Gemfile.lock` that no longer resolved.

Clone with `--recurse-submodules`, or run `git submodule update --init` — the theme is a submodule.

Deployment: pushing to `master` runs `.github/workflows/hugo.yml`, which builds and publishes to GitHub Pages. The repo's Pages source must stay set to "GitHub Actions".

## Architecture

**Theme is a submodule, not vendored.** PaperMod lives in `themes/PaperMod` as a git submodule, so it has an upgrade path (`git submodule update --remote`). Do not edit files inside `themes/` — override them by mirroring the path at project level (`layouts/…`, `assets/…`), which Hugo layers on top of the theme.

**`markup.goldmark.renderer.unsafe: true` in `hugo.yaml` is load-bearing.** The posts contain 130+ hand-written HTML tags mixed into Markdown — 22 `<center>`, 106 `<br>`, 23 `<img>`, 2 YouTube `<iframe>`, one `<table>`. With `unsafe` off, Goldmark strips all of it and the build still succeeds, so the failure is silent. Any change to markup config must be checked by counting rendered tags in `public/`, not by watching for build errors.

**Math is server-side, and `$` is deliberately not a delimiter.** `layouts/_markup/render-passthrough.html` pipes passthrough spans through `transform.ToMath` with `output: mathml`, so pages ship rendered MathML with no runtime JS and no CDN (the old setup loaded MathJax v2 from the long-dead `cdn.mathjax.org`). Only `\(…\)`, `\[…\]` and `$$…$$` are configured as delimiters. `$…$` is intentionally excluded: `WRF_Tutor`, `pyroms`, `ROMS_Tutor` and `N3nino` contain 56 bare `$VAR` shell variables that would be swallowed as math. The only real math in the corpus is 9 spans in `content/posts/MMdata.md`. If you enable `$`, you will silently corrupt four tutorials.

**Images are shared under `static/images/`, not page bundles.** Every reference is an absolute `/images/<Post>/file.png`. Page bundles were rejected because `content/posts/AJP.md` reuses four images belonging to `JuNo` (a different, unpublished post), which co-location would break. Absolute paths also survive permalink changes — the old Jekyll `../assets/images/…` relative scheme was tied to URL depth and broke whenever nesting changed.

**URLs carry dates, with the old flat URLs preserved as aliases.** `permalinks.posts: /:year/:month/:slug/` gives `/2019/12/AJP/`. Each post carries `aliases: ["/AJP/"]` so the Jekyll-era URL still resolves via a generated meta-refresh page; GitHub Pages cannot issue server-side 301s. `disablePathToLower: true` keeps the mixed-case slugs (`RNN_Nino34`, `WRF_Tutor`) that the old site used — dropping it silently changes every URL and orphans the aliases.

**Drafts are front matter, not a directory.** Jekyll kept byte-identical copies of every post in both `_drafts/` and `_posts/`; that duplication is gone. Unpublished work lives in `content/posts/` with `draft: true` (currently `JuNo`, `NetCDF4`, `Support_latex_in_github-pages`).

**Search is the theme's built-in Fuse.js index**, fed by `outputs.home: [HTML, RSS, JSON]` plus `content/search.md`. Deliberately not Pagefind: Pagefind indexes CJK better, but it would reintroduce an npm step into CI, and re-adding a package manager is exactly the failure mode this migration removed. Revisit if the corpus grows well past the current ~127 KB index.

## Verifying content changes

Build failures are not the risk here; silent content loss is. After touching markup config, the theme, or bulk-editing posts:

- Compare raw-tag counts between `content/posts/*.md` and `public/**/*.html` (`<center>`, `<iframe>`, `<br>`, `<table>`).
- Resolve every `src="/images/…"` in `public/` against the filesystem — should be 75 refs, 0 missing.
- `grep -c '<math'` should be 9 in `public/2019/01/MMdata/index.html` and **0** in every other post.
- Confirm all ten legacy aliases (`public/<Slug>/index.html`) still emit a redirect.

Note `zsh` is the shell here and does not word-split unquoted variables, so `for x in $LIST` iterates once over the whole string. Use explicit literals or arrays in verification loops.

## Known issues

- Three image files in `static/images/` are no longer referenced by any post: `MMdata/N-S_E.png`, `MMdata/OGCM.JPG` (a duplicate of the referenced `OGCM.png`), and `RNN_Wind/image-20190402160904227.png`. Left in place deliberately; delete only if the author confirms.
- The repo has **no LICENSE file**. The old root `LICENSE` (MIT, Michael Rose) covered the removed Minimal Mistakes theme, not the author's posts, and was deleted with the rest of the Jekyll tree. Add one if the posts should carry an explicit license.
- PaperMod emits two `.Language.LanguageCode`/`.LanguageDirection` deprecation warnings on build. Upstream's, harmless, fixed by a future theme bump.
