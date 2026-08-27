#!/bin/sh
# content/posts/PINNs_OperatorLearning.md 의 본문을 원문에서 다시 만든다.
# 앞머리(front matter ~ 인용 안내)는 손으로 쓴 것이라 건드리지 않고, "## Abstract"
# 부터를 갈아 끼운다.
#
#   sh tools/jats/rebuild-PINNs_OperatorLearning.sh
#
# beautifulsoup4 + lxml 이 필요하다. 사이트 빌드에는 필요 없는 일회성 도구다.
set -eu
cd "$(dirname "$0")/../.."

SRC=${SRC:-/tmp/opr-2025001.html}
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36'
# doi:10.4217/OPR.2025001 -> e-opr.org/articles/article/vR4W/ 의 전문 화면.
# e-opr 은 원시 JATS 를 내려주지 않지만 이 HTML 이 서버 렌더라 MathML 이 들어 있다.
URL='https://e-opr.org/articles/xml/vR4W/'

[ -f "$SRC" ] || curl -sL -A "$UA" "$URL" -o "$SRC"

MAP=$(i=1; while [ $i -le 12 ]; do printf 'F%d=fig%02d.webp,' "$i" "$i"; i=$((i+1)); done | sed 's/,$//')

python3 tools/opr2md.py "$SRC" \
  --id-prefix opr_2025_47_001_ \
  --img-prefix /images/PINNs_OperatorLearning \
  --img-map "$MAP" \
  --math tools/jats/opr-2025001-math.json > /tmp/opr-body.md

python3 - <<'PY'
import pathlib
p = pathlib.Path("content/posts/PINNs_OperatorLearning.md")
p.write_text(p.read_text().split("## Abstract", 1)[0] +
             pathlib.Path("/tmp/opr-body.md").read_text())
PY
echo "본문을 다시 만들었다. hugo --minify 후 python3 tools/verify_build.py 로 확인할 것."
# 그림은 https://e-opr.org/media/sites/opr/2025-047-00/N00804701/images/opr_47_01_F<n>.jpg
# 를 받아 `convert -quality 88` 로 webp 로 바꾼 것이다 (3.2 MB -> 0.5 MB).
