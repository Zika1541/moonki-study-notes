# 흐름 그림(-flow.html)의 장면을 모두 펼쳐 한 장 그림(study/onesheet/<id>.jpg)으로 만든다.
# 쓰는 법: bash study/onesheet/tools/make.sh            (전부)
#          bash study/onesheet/tools/make.sh <흐름 html>  (하나만)
set -e
T=$(cd "$(dirname "$0")" && pwd); R=$(cd "$T/../../.." && pwd); mkdir -p $R/study/onesheet
FILES="$@"; [ -z "$FILES" ] && FILES="$R/anthropic-papers/visuals/*-flow.html $R/lab-papers/visuals/*-flow.html $R/lab-papers/visuals/2026-12-10-aim-sciqa-method.html"
for f in $FILES; do
  f=$(cd "$(dirname $f)" && pwd)/$(basename $f)
  b=$(basename $f .html); id=${b%-flow}; id=${id%-method}; tmp=/tmp/onesheet/$id
  w=$(grep -oE '\[\[?[0-9]{3,5},\{' $f | grep -oE '[0-9]+' | sort -n | tail -1); w=$(( ${w:-0} + 1200 )); [ $w -lt 2000 ] && w=2000
  rm -rf $tmp; node $T/shoot.js $f $tmp $w
  python3 - "$R" "$id" "$tmp" "$T" <<'PY'
import json,sys,subprocess
R,id,tmp,T=sys.argv[1:]
d={p['id']:p for p in json.load(open(R+'/study/papers.json'))}[id]
tr='오전 Anthropic' if d['track']=='anthropic' else '오후 연구실'
subprocess.run(['python3',T+'/compose.py',tmp,d['title'],d['date']+' · '+tr,d.get('hannun',''),'x'],check=True)
PY
  node $T/snap.js $tmp/sheet.html $R/study/onesheet/$id.jpg
  echo "만듦: study/onesheet/$id.jpg"
done
