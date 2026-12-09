#!/usr/bin/env python3
"""Frontiers JATS XML -> 이 저장소용 마크다운.

Frontiers 의 /full HTML 은 수식 자리를 **빈 <span> 으로** 내려보내고 브라우저에서
채운다. 그래서 화면을 긁으면 수식이 통째로 사라진 채 성공한 것처럼 보인다.
반드시 `/xml/nlm` 의 JATS 를 소스로 쓴다 (MathML 이 들어 있다).

수식은 MathML 을 그대로 심지 않고 LaTeX 으로 옮겨 `\\(…\\)` / `\\[…\\]` 로 내보낸다.
저장소의 수식 경로가 passthrough -> transform.ToMath 이고, tools/verify_build.py 의
검사 4번이 **구분자 개수 == 렌더된 <math> 개수** 를 요구하기 때문이다. 날 MathML 을
넣으면 그 검사가 깨진다. 옮긴 LaTeX 은 --math 로 주는 JSON 에서 읽는다(수식 id -> LaTeX).

사용:
  jats2md.py article.xml --img-prefix /images/Slug --img-map g001=fig001.webp,... \
             --math math.json > body.md
"""
import argparse, json, pathlib, re, sys, urllib.parse
from bs4 import BeautifulSoup

MD, HTML = "md", "html"


def esc(t, mode):
    if mode == HTML:
        return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    t = t.replace("\\", "\\\\")
    # 대괄호를 백슬래시로 이스케이프하면 안 된다. 이 저장소는 \\[ … \\] 가 수식 구분자라
    # \\[RS-2022-00155915, …\\] 같은 과제번호가 통째로 수식으로 렌더된다 (빌드는 성공한다).
    t = t.replace("[", "&#91;").replace("]", "&#93;")
    # GFM 취소선은 물결표 하나로도 열리므로 "0~5일과 5~10일"이 0<del>5일과 5</del>10일 이 된다.
    for ch in "*_`<~":
        t = t.replace(ch, "\\" + ch)
    return t


class Converter:
    def __init__(self, soup, math, img_prefix, img_map, id_prefix=""):
        self.s, self.math, self.prefix, self.imgs = soup, math, img_prefix.rstrip("/"), img_map
        self.idpfx = id_prefix   # JATS id 가 ATMOS_2025_v35n2_263_B2 처럼 길면 떼어낸다

    def aid(self, i):
        i = i or ""
        return i[len(self.idpfx):] if self.idpfx and i.startswith(self.idpfx) else i

    # ---- 인라인 -------------------------------------------------------
    def inline(self, node, mode=MD):
        out = []
        for c in node.children:
            if isinstance(c, str):
                out.append(esc(str(c), mode))
                continue
            n, txt = c.name, self.inline(c, mode)
            if n == "bold":
                out.append(f"<strong>{txt}</strong>" if mode == HTML else f"**{txt}**")
            elif n == "italic":
                out.append(f"<em>{txt}</em>" if mode == HTML else f"*{txt}*")
            elif n in ("sup", "sub"):
                out.append(f"<{n}>{txt}</{n}>")
            elif n == "break":
                out.append("<br>")
            elif n == "xref":
                out.append(self.xref(c, txt, mode))
            elif n in ("inline-formula", "disp-formula"):
                out.append(self.formula(c, block=(n == "disp-formula"), mode=mode))
            elif n in ("ext-link", "uri"):
                href = c.get("xlink:href") or txt
                out.append(f'<a href="{href}">{txt}</a>' if mode == HTML else f"[{txt}]({href})")
            elif n in ("graphic", "label"):
                pass
            else:
                out.append(txt)
        return "".join(out)

    def xref(self, c, txt, mode):
        txt = re.sub(r"\s+", " ", txt).strip()   # 줄바꿈이 링크 텍스트에 끼면 마크다운이 깨진다
        rt, rid = c.get("ref-type"), (c.get("rid") or "").split()[0] if c.get("rid") else ""
        if rt in ("bibr", "fig", "table") and rid:
            rid = self.aid(rid)
            return f'<a href="#{rid}">{txt}</a>' if mode == HTML else f"[{txt}](#{rid})"
        return txt  # aff / author-notes 는 본문에서 의미가 없다

    def formula(self, node, block, mode=MD):
        m = node.find("math")
        mid = m.get("id") if m else None
        spec = self.math.get(mid)
        if spec is None:
            raise SystemExit(f"수식 {mid} 의 LaTeX 이 --math 에 없다")
        if mode == HTML:
            # 그림 캡션·표 칸은 원시 HTML 덩어리로 나가고, 그 안에서는 goldmark 의
            # passthrough 가 돌지 않는다. \(…\) 를 넣으면 글자 그대로 찍히고,
            # 반대로 MathML 을 넣으면 구분자 없이 <math> 만 늘어 verify 검사 4번이
            # 깨진다. 그래서 이 자리에는 평범한 HTML 대체 표기를 쓴다.
            if not (isinstance(spec, dict) and spec.get("html")):
                raise SystemExit(f"수식 {mid} 가 HTML 문맥에 있다. --math 에 "
                                 f'{{"tex": …, "html": …}} 로 대체 표기를 줘야 한다')
            return spec["html"]
        tex = spec["tex"] if isinstance(spec, dict) else spec
        return f"\\[\n{tex}\n\\]" if block else f"\\({tex}\\)"

    # ---- 블록 ---------------------------------------------------------
    def caption(self, node):
        """<caption> 안이 <p> 인 저널도 있고 <title> 인 저널도 있다."""
        cap = node.find("caption")
        if not cap:
            return ""
        inner = cap.find(["p", "title"])
        return re.sub(r"\s+", " ", self.inline(inner, HTML)).strip() if inner else ""

    def imgkey(self, href):
        """그림 파일명에서 지도용 열쇠를 뽑는다. fmars-10-1309609-g001 -> g001,
        ATMOS_2025_v35n2_263_f001 -> f001. 마지막 것을 쓴다."""
        m = re.findall(r"[gf]\d+", href)
        if not m:
            raise SystemExit(f"그림 열쇠를 못 찾았다: {href}")
        return m[-1]

    def fig(self, f):
        fid, label = self.aid(f.get("id")), f.find("label").get_text(strip=True)
        cap = self.caption(f)
        g = f.find("graphic").get("xlink:href")
        key = self.imgkey(g)
        src = f"{self.prefix}/{self.imgs[key]}"
        return (f'<figure id="{fid}" class="paper-figure">\n'
                f'<img src="{src}" alt="{label}" loading="lazy">\n'
                f'<figcaption><strong>{label}</strong> {cap}</figcaption>\n'
                f'</figure>')

    def table(self, tw):
        tid, label = self.aid(tw.get("id")), tw.find("label").get_text(strip=True)
        cap = self.caption(tw)
        def rows_of(parent):
            out = []
            for tr in parent.find_all("tr"):
                cells = []
                for cell in tr.find_all(["th", "td"]):
                    a = cell.get("align")
                    attr = f' style="text-align:{a}"' if a in ("center", "right") else ""
                    # colspan/rowspan 을 빠뜨리면 머리행이 통째로 밀린다 (Table 3, 4)
                    for k in ("colspan", "rowspan"):
                        if cell.get(k):
                            attr += f' {k}="{cell[k]}"'
                    inner = re.sub(r"\s+", " ", self.inline(cell, HTML)).strip()
                    cells.append(f"<{cell.name}{attr}>{inner}</{cell.name}>")
                out.append("<tr>" + "".join(cells) + "</tr>")
            return out

        t = tw.find("table")
        rows = []
        for part in ("thead", "tbody"):
            sub = t.find(part)
            if sub:
                rows.append(f"<{part}>" + "".join(rows_of(sub)) + f"</{part}>")
        if not rows:
            rows = rows_of(t)
        foot = ""
        tf = tw.find("table-wrap-foot")
        if tf:
            foot = "".join(f"<p>{self.inline(p, HTML)}</p>" for p in tf.find_all("p"))
            foot = f"<figcaption class=\"paper-table__foot\">{foot}</figcaption>"
        return (f'<figure id="{tid}" class="paper-table">\n'
                f'<figcaption><strong>{label}</strong> {cap}</figcaption>\n'
                f'<div class="paper-table__scroll"><table>\n' + "\n".join(rows) +
                f"\n</table></div>\n{foot}\n</figure>")

    def sec(self, sec, level):
        label = sec.find("label", recursive=False)
        title = sec.find("title", recursive=False)
        head = " ".join(x.get_text(strip=True) for x in (label, title) if x)
        out = ["#" * level + " " + head] if head else []
        for ch in sec.find_all(recursive=False):
            if ch.name in ("label", "title"):
                continue
            out.append(self.block(ch, level))
        return "\n\n".join(x for x in out if x)

    def block(self, ch, level):
        if ch.name == "sec":
            return self.sec(ch, level + 1)
        if ch.name == "p":
            return self.inline(ch)
        if ch.name == "fig":
            return self.fig(ch)
        if ch.name == "table-wrap":
            return self.table(ch)
        if ch.name == "disp-formula":
            return self.formula(ch, block=True)
        raise SystemExit(f"처리하지 않은 블록: {ch.name}")

    # ---- 참고문헌 ------------------------------------------------------
    def refs(self):
        rl = self.s.find("ref-list")
        items = []
        for r in rl.find_all("ref"):
            cit = r.find(["citation", "element-citation", "mixed-citation"])
            ann = cit.find("annotation") if cit else None
            if ann:
                # 서지 요소를 쪼개지 않고 통째로 넣는 저널이 있다 (Atmosphere).
                txt = re.sub(r"\s+", " ", self.inline(ann.find("p"), HTML)).strip()
                items.append(f'<li id="{self.aid(r.get("id"))}">{txt}</li>')
                continue
            parts = []
            for c in cit.children:
                if isinstance(c, str):
                    parts.append(esc(str(c), HTML))
                elif c.name == "person-group":
                    names = [" ".join(x.get_text(strip=True) for x in
                                      (n.find("surname"), n.find("given-names")) if x)
                             for n in c.find_all("name")]
                    if c.find("collab"):
                        names += [x.get_text(strip=True) for x in c.find_all("collab")]
                    parts.append(esc(", ".join(names), HTML))
                elif c.name == "source":
                    parts.append(f"<em>{esc(c.get_text(strip=True), HTML)}</em>")
                elif c.name == "pub-id" and c.get("pub-id-type") == "doi":
                    d = c.get_text(strip=True)
                    # DOI 에 <, > 가 들어가는 경우가 있다 (1520-0442 계열). 인코딩하지 않으면
                    # href 안에서 태그처럼 잘린다.
                    href = "https://doi.org/" + urllib.parse.quote(d, safe="/:()._;-")
                    parts.append(f'<a href="{href}">{esc(d, HTML)}</a>')
                elif c.name == "uri":
                    u = c.get("xlink:href") or c.get_text(strip=True)
                    parts.append(f'<a href="{u}">{esc(c.get_text(strip=True), HTML)}</a>')
                else:
                    parts.append(self.inline(c, HTML) if c.find(True) else
                                 esc(c.get_text(strip=True), HTML))
            txt = re.sub(r"\s+", " ", "".join(parts)).strip()
            txt = txt.replace(" .", ".").replace(" ,", ",").replace("( ", "(").replace(" )", ")")
            items.append(f'<li id="{self.aid(r.get("id"))}">{txt}</li>')
        return '<ol class="paper-refs">\n' + "\n".join(items) + "\n</ol>"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("xml")
    ap.add_argument("--img-prefix", required=True)
    ap.add_argument("--img-map", required=True, help="g001=fig001.webp,g002=...")
    ap.add_argument("--math", required=True, help="수식 id -> LaTeX 인 JSON 파일")
    ap.add_argument("--id-prefix", default="", help="긴 JATS id 에서 떼어낼 접두사")
    a = ap.parse_args()

    soup = BeautifulSoup(pathlib.Path(a.xml).read_text(encoding="utf-8"), "xml")
    imgs = dict(kv.split("=", 1) for kv in a.img_map.split(","))
    math = json.loads(pathlib.Path(a.math).read_text(encoding="utf-8"))
    cv = Converter(soup, math, a.img_prefix, imgs, a.id_prefix)

    # 국문 저널은 <abstract> 없이 <trans-abstract xml:lang="en"> 만 싣기도 한다.
    ab = soup.find("abstract") or soup.find("trans-abstract")
    out = ["## Abstract", cv.inline(ab.find("p"))]
    for sec in soup.find("body").find_all("sec", recursive=False):
        out.append(cv.sec(sec, 2))
    back = soup.find("back")
    for ack in back.find_all("ack", recursive=False):
        out.append("## Acknowledgements")
        out += [cv.inline(p) for p in ack.find_all("p")]
    for sec in back.find_all("sec", recursive=False):
        out.append(cv.sec(sec, 2))
    out += ["## References", cv.refs()]
    print("\n\n".join(out))


if __name__ == "__main__":
    main()
