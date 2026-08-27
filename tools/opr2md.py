#!/usr/bin/env python3
"""e-opr.org 의 전문 HTML(JATS 를 렌더한 /articles/xml/<key>/) -> 이 저장소용 마크다운.

Ocean and Polar Research 는 원시 JATS 를 내려주지 않는다(/articles/xml/... 는 XML 이
아니라 HTML 이다). 다행히 그 HTML 은 서버에서 렌더한 것이라 MathML·그림·표·참고문헌이
모두 들어 있다. Frontiers 와 달리 수식이 빈 <span> 이 아니다 — tools/jats2md.py 의
설명 참조.

수식은 MathML 을 그대로 심지 않고 LaTeX 으로 옮겨 `\\(…\\)` / `\\[…\\]` 로 내보낸다.
tools/verify_build.py 의 검사 4번이 **구분자 개수 == 렌더된 <math> 개수** 를 요구하기
때문이다. 대응표는 --math 로 주는 JSON(수식 id 접미사 -> LaTeX)에서 읽는다.

사용:
  opr2md.py article.html --id-prefix opr_2025_47_001_ \
            --img-prefix /images/Slug --img-map F1=fig01.webp,... --math math.json
"""
import argparse, json, pathlib, re, sys
from bs4 import BeautifulSoup

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from jats2md import esc, MD, HTML   # 대괄호 이스케이프 규칙을 공유해야 한다


class Converter:
    def __init__(self, soup, math, prefix, img_prefix, imgs):
        self.s, self.math, self.pfx = soup, math, prefix
        self.img_prefix, self.imgs = img_prefix.rstrip("/"), imgs
        self.view = soup.find("div", class_="xmlView")
        self.sub_titles = self._sub_titles()

    def _sub_titles(self):
        """차례에서 2단계 제목을 뽑는다. 본문의 소제목 <p> 는 class 가 없어서
        차례와 대조하는 것 말고는 구별할 방법이 없다."""
        out = set()
        toc = self.view.find("div", class_="xmlContentsList")
        for li in toc.find_all("li"):
            t = li.get_text("", strip=False)
            if t.startswith("\xa0"):
                out.add(t.strip())
        return out

    def anchor(self, href):
        """#opr_2025_47_001_r35 -> r35"""
        if not href or not href.startswith("#"):
            return None
        a = href[1:]
        return a[len(self.pfx):] if a.startswith(self.pfx) else None

    # ---- 인라인 -------------------------------------------------------
    def inline(self, node, mode=MD):
        out = []
        for c in node.children:
            if isinstance(c, str):
                out.append(esc(str(c).replace("\xa0", " "), mode))
                continue
            n = c.name
            if n == "math":
                out.append(self.formula(c, block=False))
                continue
            if n == "a":
                cls = c.get("class") or []
                if "anchor" in cls:          # 빈 이름표
                    continue
                txt = re.sub(r"\s+", " ", self.inline(c, mode)).strip()
                tgt = self.anchor(c.get("href"))
                if tgt and not tgt.startswith("aff"):
                    out.append(f'<a href="#{tgt}">{txt}</a>' if mode == HTML
                               else f"[{txt}](#{tgt})")
                else:
                    out.append(txt)
                continue
            txt = self.inline(c, mode)
            if n in ("b", "strong"):
                out.append(f"<strong>{txt}</strong>" if mode == HTML else f"**{txt}**")
            elif n in ("i", "em"):
                out.append(f"<em>{txt}</em>" if mode == HTML else f"*{txt}*")
            elif n in ("sup", "sub"):
                out.append(f"<{n}>{txt}</{n}>")
            elif n == "br":
                out.append("<br>")
            else:
                out.append(txt)
        return "".join(out)

    def formula(self, m, block, tag=None):
        key = m.get("id", "")
        key = key[len(self.pfx):] if key.startswith(self.pfx) else key
        tex = self.math.get(key)
        if tex is None:
            raise SystemExit(f"수식 {key} 의 LaTeX 이 --math 에 없다")
        if not block:
            return f"\\({tex}\\)"
        if tag:
            # \tag 를 붙이면 KaTeX 이 수식을 mtable 로 감싸는데, MathML 의 mtable 은
            # displaystyle 기본값이 false 라 분수와 합 기호가 인라인 크기로 줄어든다.
            # 번호를 붙이는 순간 \displaystyle 을 같이 넣어야 한다.
            tex = f"\\displaystyle {tex}\\tag{{{tag}}}"
        return f"\\[\n{tex}\n\\]"

    # ---- 블록 ---------------------------------------------------------
    def figure(self, panel):
        fid = self.anchor("#" + panel.find("a", class_="anchor")["id"])
        label = panel.find("h5", class_="label").get_text(strip=True)
        cap = panel.find("div", class_="caption")
        cap = re.sub(r"\s+", " ", self.inline(cap.find(["h3", "h4"]), HTML)).strip() if cap else ""
        src = f"{self.img_prefix}/{self.imgs[fid]}"
        return (f'<figure id="{fid}" class="paper-figure">\n'
                f'<img src="{src}" alt="{label}" loading="lazy">\n'
                f'<figcaption><strong>{label}</strong> {cap}</figcaption>\n'
                f'</figure>')

    def table(self, panel):
        tid = self.anchor("#" + panel.find("a", class_="anchor")["id"])
        label = panel.find("h5", class_="label").get_text(strip=True)
        cap = panel.find("div", class_="caption")
        cap = re.sub(r"\s+", " ", self.inline(cap.find(["h3", "h4"]), HTML)).strip() if cap else ""
        rows = []
        for i, tr in enumerate(panel.find("table").find_all("tr")):
            cells = []
            for td in tr.find_all(["td", "th"]):
                tag = "th" if i == 0 else "td"      # 원본은 머리행도 td 로 나온다
                attr = ""
                for k in ("colspan", "rowspan"):
                    if td.get(k):
                        attr += f' {k}="{td[k]}"'
                cells.append(f"<{tag}{attr}>"
                             f"{re.sub(r'\s+', ' ', self.inline(td, HTML)).strip()}</{tag}>")
            rows.append("<tr>" + "".join(cells) + "</tr>")
        head = f"<thead>{rows[0]}</thead>" if rows else ""
        body = "<tbody>" + "".join(rows[1:]) + "</tbody>" if len(rows) > 1 else ""
        return (f'<figure id="{tid}" class="paper-table">\n'
                f'<figcaption><strong>{label}</strong> {cap}</figcaption>\n'
                f'<div class="paper-table__scroll"><table>{head}{body}</table></div>\n'
                f'</figure>')

    def equation(self, panel):
        eid = self.anchor("#" + panel.find("a", class_="anchor")["id"])
        num = panel.find("h5", class_="label")
        num = num.get_text(strip=True).strip("()") if num else None
        out = self.formula(panel.find("math"), block=True, tag=num)
        return f'<div id="{eid}" class="paper-eq-anchor"></div>\n\n{out}'

    def section(self, sec):
        out = []
        for ch in sec.find_all(recursive=False):
            cls = ch.get("class") or []
            if ch.name == "a":
                continue
            if ch.name == "p":
                if "xmlTitle" in cls:
                    out.append("## " + ch.get_text(" ", strip=True))
                    continue
                txt = self.inline(ch).strip()
                if not txt:
                    continue
                if txt in self.sub_titles:
                    out.append("### " + txt)
                else:
                    out.append(txt)
            elif "graphic-style" in cls:
                out.append(self.figure(ch.find("div", class_="fig")))
            elif "table-wrap" in cls:
                out.append(self.table(ch))
            elif "disp-formula" in cls:
                out.append(self.equation(ch))
            else:
                raise SystemExit(f"처리하지 않은 블록: {ch.name} {cls}")
        return "\n\n".join(out)

    def refs(self):
        rl = self.view.find("div", class_="ref-list")
        items = []
        for row in rl.find_all("div", class_="row"):
            rid = self.anchor("#" + row.find("a", class_="ref-anchor")["id"])
            p = row.find("div", class_="citation").find("p")
            txt = re.sub(r"\s+", " ", self.inline(p, HTML)).strip()
            # 본문에 "doi:10.xxxx/yyy" 가 평문으로 들어 있다. 링크로 바꾼다.
            txt = re.sub(r"doi:(\S+?)\.?$",
                         lambda m: f'doi:<a href="https://doi.org/{m.group(1)}">{m.group(1)}</a>',
                         txt)
            items.append(f'<li id="{rid}">{txt}</li>')
        return '<ol class="paper-refs">\n' + "\n".join(items) + "\n</ol>"

    def run(self):
        out = []
        ab = self.view.find("div", class_="abstract")
        out += ["## Abstract", self.inline(ab.find("p")).strip()]
        for sec in self.view.find("div", id="article-body").find_all("div", class_="section",
                                                                     recursive=False):
            out.append(self.section(sec))
        for back in self.view.find("div", id="article-back").find_all("div", class_="back-section"):
            title = back.find(["h2", "h3"]).get_text(strip=True)
            if title.lower().startswith("reference"):
                out += ["## References", self.refs()]
            else:
                out.append("## " + title)
                out += [self.inline(p).strip() for p in back.find_all("p")]
        return "\n\n".join(x for x in out if x)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("html")
    ap.add_argument("--id-prefix", required=True)
    ap.add_argument("--img-prefix", required=True)
    ap.add_argument("--img-map", required=True, help="F1=fig01.webp,F2=...")
    ap.add_argument("--math", required=True)
    a = ap.parse_args()

    soup = BeautifulSoup(pathlib.Path(a.html).read_text(encoding="utf-8"), "lxml")
    for t in soup(["script", "style"]):
        t.decompose()
    cv = Converter(soup, json.loads(pathlib.Path(a.math).read_text(encoding="utf-8")),
                   a.id_prefix, a.img_prefix,
                   dict(kv.split("=", 1) for kv in a.img_map.split(",")))
    print(cv.run())


if __name__ == "__main__":
    main()
