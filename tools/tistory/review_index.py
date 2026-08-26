#!/usr/bin/env python3
"""초안 검토용 색인 페이지를 만든다.

180편을 목록 페이지로 하나씩 넘겨 보는 것은 느리다. 원본 카테고리별로 묶은 표를
한 장으로 만들고, 각 줄에 체크박스를 붙여 그 자리에서 고를 수 있게 한다.
고른 것은 브라우저 localStorage 에 남으므로 새로고침하거나 글을 보고 돌아와도 유지된다.

이 페이지 자체도 draft 라서 공개 사이트에는 나가지 않는다.
hugo.yaml 의 markup.goldmark.renderer.unsafe 가 true 라서 아래 HTML 이 그대로 렌더된다.
"""
import argparse, collections, glob, html, json, pathlib, re

CSS = """
<style>
#rv { font-size: .92rem; }
#rv table { width: 100%; border-collapse: collapse; margin: .4rem 0 1.6rem; }
#rv th, #rv td { padding: .35rem .5rem; border-bottom: 1px solid rgba(var(--color-neutral-300), .5);
                 text-align: left; vertical-align: top; }
.dark #rv th, .dark #rv td { border-bottom-color: rgba(var(--color-neutral-700), .7); }
#rv th { font-weight: 600; white-space: nowrap;
         border-bottom: 2px solid rgba(var(--color-primary-400), .6); }
#rv td.n, #rv th.n { text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; }
#rv td.c { width: 2.2rem; text-align: center; }
#rv tr.on { background: rgba(var(--color-primary-400), .12); }
#rv .id { font-variant-numeric: tabular-nums; color: rgb(var(--color-neutral-500)); }
#rv .warn { color: rgb(var(--color-primary-600)); }
.dark #rv .warn { color: rgb(var(--color-primary-400)); }
#rv h2 { margin-top: 2rem; scroll-margin-top: 9rem; }
#rv input[type=checkbox] { width: 1.05rem; height: 1.05rem; cursor: pointer;
                           accent-color: rgb(var(--color-primary-500)); }
#rvbar { position: sticky; top: 5.5rem; z-index: 30; margin: 1rem 0 1.5rem;
         padding: .75rem .9rem; border-radius: .6rem;
         border: 1px solid rgba(var(--color-neutral-300), .8);
         background: rgba(var(--color-neutral), .96);
         backdrop-filter: blur(8px); }
.dark #rvbar { border-color: rgba(var(--color-neutral-700), .9);
               background: rgba(var(--color-neutral-800), .96); }
#rvbar .row { display: flex; flex-wrap: wrap; gap: .5rem; align-items: center; }
#rvbar button { padding: .25rem .7rem; font-size: .85rem; border-radius: .4rem; cursor: pointer;
                border: 1px solid rgba(var(--color-neutral-400), .8); background: transparent;
                color: inherit; }
#rvbar button:hover { border-color: rgb(var(--color-primary-500));
                      color: rgb(var(--color-primary-600)); }
.dark #rvbar button:hover { color: rgb(var(--color-primary-400)); }
#rvcount { font-weight: 700; color: rgb(var(--color-primary-600)); }
.dark #rvcount { color: rgb(var(--color-primary-400)); }
#rvlist { width: 100%; margin-top: .55rem; min-height: 3.2rem; font-size: .85rem;
          font-family: var(--font-mono); line-height: 1.5; padding: .5rem .6rem;
          border-radius: .4rem; resize: vertical;
          border: 1px solid rgba(var(--color-neutral-300), .8);
          background: rgba(var(--color-neutral-100), .6); color: inherit; }
.dark #rvlist { border-color: rgba(var(--color-neutral-700), .9);
                background: rgba(var(--color-neutral-900), .6); }
#rv .hidden { display: none; }
</style>
"""

JS = """
<script>
(function () {
  var KEY = 'nwp-review-picks';
  var root = document.getElementById('rv');
  if (!root) return;
  var boxes = [].slice.call(root.querySelectorAll('input.pick'));
  var out = document.getElementById('rvlist');
  var count = document.getElementById('rvcount');
  var mode = 'all';

  function load() {
    try { return new Set(JSON.parse(localStorage.getItem(KEY) || '[]')); }
    catch (e) { return new Set(); }          // 사생활 보호 창 등에서 막힐 수 있다
  }
  function save(set) {
    try { localStorage.setItem(KEY, JSON.stringify([].concat(Array.from(set)))); } catch (e) {}
  }

  var picked = load();

  function ids() {
    return boxes.filter(function (b) { return b.checked; })
                .map(function (b) { return parseInt(b.dataset.id, 10); })
                .sort(function (a, b) { return a - b; });
  }
  function render() {
    var list = ids();
    count.textContent = list.length;
    out.value = list.join(', ');
    boxes.forEach(function (b) {
      b.closest('tr').classList.toggle('on', b.checked);
      var show = mode === 'all' || (mode === 'on') === b.checked;
      b.closest('tr').classList.toggle('hidden', !show);
    });
    // 분류별 전체선택 상태와 빈 분류 접기
    root.querySelectorAll('input.all').forEach(function (a) {
      var kids = boxes.filter(function (b) { return b.dataset.cat === a.dataset.cat; });
      var on = kids.filter(function (b) { return b.checked; }).length;
      a.checked = on === kids.length && kids.length > 0;
      a.indeterminate = on > 0 && on < kids.length;
      var vis = kids.some(function (b) { return !b.closest('tr').classList.contains('hidden'); });
      var sec = document.getElementById('sec-' + a.dataset.cat);
      if (sec) sec.classList.toggle('hidden', !vis);
    });
    save(new Set(list));
  }

  boxes.forEach(function (b) {
    b.checked = picked.has(parseInt(b.dataset.id, 10));
    b.addEventListener('change', render);
  });
  root.querySelectorAll('input.all').forEach(function (a) {
    a.addEventListener('change', function () {
      boxes.filter(function (b) { return b.dataset.cat === a.dataset.cat; })
           .forEach(function (b) { b.checked = a.checked; });
      render();
    });
  });

  document.getElementById('rv-copy').addEventListener('click', function () {
    out.select();
    var ok = false;
    try { ok = document.execCommand('copy'); } catch (e) {}
    if (navigator.clipboard) { navigator.clipboard.writeText(out.value).catch(function () {}); ok = true; }
    this.textContent = ok ? '복사됨' : '아래에서 직접 복사하세요';
    var t = this;
    setTimeout(function () { t.textContent = '번호 복사'; }, 1600);
  });
  document.getElementById('rv-clear').addEventListener('click', function () {
    if (!confirm('선택을 모두 지울까요?')) return;
    boxes.forEach(function (b) { b.checked = false; });
    render();
  });
  document.querySelectorAll('#rvbar .filter').forEach(function (f) {
    f.addEventListener('click', function () {
      mode = f.dataset.mode;
      document.querySelectorAll('#rvbar .filter').forEach(function (x) {
        x.style.borderColor = ''; x.style.color = '';
      });
      f.style.borderColor = 'rgb(var(--color-primary-500))';
      render();
    });
  });

  render();
})();
</script>
"""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--report", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    man = {p["id"]: p for p in json.loads(pathlib.Path(a.manifest).read_text(encoding="utf-8"))}
    rep = {r["id"]: r for r in json.loads(pathlib.Path(a.report).read_text(encoding="utf-8"))}

    rows = []
    for f in glob.glob("content/posts/tistory/*.md"):
        src = pathlib.Path(f).read_text(encoding="utf-8")
        if "\ndraft: true" not in src:
            continue            # 이미 공개한 글은 검토 목록에 다시 올리지 않는다
        pid = int(re.search(r"^tistory_id: (\d+)$", src, re.M).group(1))
        slug = re.search(r'^slug: "(.*?)"$', src, re.M).group(1)
        d = re.search(r"^date: (\d{4})-(\d{2})-(\d{2})", src, re.M)
        body = src.split("---", 2)[2]
        w = rep.get(pid, {}).get("warn", [])
        rows.append(dict(
            id=pid, title=man[pid]["title"], cat=man[pid]["category"] or "(분류 없음)",
            url=f"/{d.group(1)}/{d.group(2)}/{slug}/", date=f"{d.group(1)}-{d.group(2)}-{d.group(3)}",
            chars=man[pid]["text_len"], imgs=len(man[pid]["local_images"]),
            yt=len(man[pid]["youtube"]), code=body.count("```") // 2,
            dead=sum(1 for x in w if "죽은 링크" in x),
            lost=sum(1 for x in w if "이미지 소실" in x)))

    by_cat = collections.defaultdict(list)
    for r in rows:
        by_cat[r["cat"]].append(r)
    order = sorted(by_cat, key=lambda c: (-len(by_cat[c]), c))
    cid = {c: f"c{i}" for i, c in enumerate(order)}

    p = ["---", 'title: "초안 검토 목록"',
         'description: "티스토리에서 옮겨 온 초안 180편 — 공개할 글을 여기서 고른다"',
         "draft: true", "showTableOfContents: true", "showDate: false", "showAuthor: false",
         "showReadingTime: false", "showPagination: false", "showTaxonomies: false", "---", "",
         CSS.strip(), "",
         f"아직 공개하지 않은 **{len(rows)}편**입니다. 공개한 글은 이 목록에서 빠집니다.",
         "",
         "**공개할 글에 체크**하시면 아래 상자에 번호가 모입니다. "
         "다 고르신 뒤 「번호 복사」를 눌러 저에게 붙여 주세요.",
         "",
         "체크는 이 브라우저에 저장되므로 글을 열어 보고 돌아오거나 새로고침해도 남아 있습니다. "
         "제목은 새 탭에서 열립니다.",
         "",
         '<div id="rvbar">',
         '  <div class="row">',
         '    <strong>선택 <span id="rvcount">0</span>편</strong>',
         '    <button id="rv-copy" type="button">번호 복사</button>',
         '    <button id="rv-clear" type="button">선택 지우기</button>',
         '    <span style="opacity:.6">|</span>',
         '    <button class="filter" data-mode="all" type="button">전체</button>',
         '    <button class="filter" data-mode="on" type="button">고른 것만</button>',
         '    <button class="filter" data-mode="off" type="button">안 고른 것만</button>',
         '  </div>',
         '  <textarea id="rvlist" readonly '
         'placeholder="아직 고른 글이 없습니다."></textarea>',
         '</div>', "",
         '<div id="rv">']

    for c in order:
        items = sorted(by_cat[c], key=lambda r: r["date"])
        k = cid[c]
        p += [f'<section id="sec-{k}">',
              f'<h2 id="{k}">{html.escape(c)} <span class="id">({len(items)}편)</span></h2>',
              '<table><thead><tr>',
              f'<th class="c"><input type="checkbox" class="all" data-cat="{k}" title="이 분류 전체"></th>',
              '<th class="n">번호</th><th>날짜</th><th>제목</th><th class="n">분량</th>',
              '<th class="n">그림</th><th class="n">영상</th><th class="n">코드</th>',
              '<th class="n">소실</th><th class="n">죽은링크</th>',
              '</tr></thead><tbody>']
        for r in items:
            def z(n, cls=""):
                return f'<span class="{cls}">{n}</span>' if n else ""
            p.append(
                f'<tr>'
                f'<td class="c"><input type="checkbox" class="pick" data-id="{r["id"]}" data-cat="{k}"></td>'
                f'<td class="n"><span class="id">{r["id"]}</span></td>'
                f'<td>{r["date"]}</td>'
                f'<td><a href="{r["url"]}" target="_blank" rel="noopener">{html.escape(r["title"])}</a></td>'
                f'<td class="n">{r["chars"]:,}</td>'
                f'<td class="n">{z(r["imgs"])}</td><td class="n">{z(r["yt"])}</td>'
                f'<td class="n">{z(r["code"])}</td>'
                f'<td class="n">{z(r["lost"], "warn")}</td><td class="n">{z(r["dead"], "warn")}</td>'
                f'</tr>')
        p += ['</tbody></table>', '</section>']

    p += ['</div>', "", JS.strip(), ""]
    pathlib.Path(a.out).write_text("\n".join(p), encoding="utf-8")
    print(f"{len(rows)}편 / {len(by_cat)}개 분류 -> {a.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
