#!/bin/sh
# content/posts/ENSO_WeightedLoss.md 의 본문을 원문에서 다시 만든다.
# 앞머리(front matter ~ 인용 안내)는 손으로 쓴 것이라 건드리지 않고, "## Abstract"
# 부터를 갈아 끼운다.
#
#   sh tools/jats/rebuild-ENSO_WeightedLoss.sh
#
# beautifulsoup4 + lxml 이 필요하다. 사이트 빌드에는 필요 없는 일회성 도구이므로
# 저장소 의존성이 아니다.
set -eu
cd "$(dirname "$0")/../.."

XML=${XML:-/tmp/fmars-1309609.xml}
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36'
URL='https://www.frontiersin.org/journals/marine-science/articles/10.3389/fmars.2023.1309609/xml/nlm'

# /full 페이지가 아니라 JATS 를 받아야 한다. /full 은 수식을 빈 <span> 으로 내려보낸다.
[ -f "$XML" ] || curl -sL -A "$UA" "$URL" -o "$XML"

MAP=$(for i in 001 002 003 004 005 006 007 008 009 010 011; do
        printf 'g%s=fig%s.webp,' "$i" "$i"; done | sed 's/,$//')

python3 tools/jats2md.py "$XML" \
  --img-prefix /images/ENSO_WeightedLoss \
  --img-map "$MAP" \
  --math tools/jats/fmars-1309609-math.json > /tmp/enso-body.md

python3 - <<'PY'
import pathlib
p = pathlib.Path("content/posts/ENSO_WeightedLoss.md")
p.write_text(p.read_text().split("## Abstract", 1)[0] +
             pathlib.Path("/tmp/enso-body.md").read_text())
PY
echo "본문을 다시 만들었다. hugo --minify 후 python3 tools/verify_build.py 로 확인할 것."
