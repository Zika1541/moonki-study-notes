#!/usr/bin/env python3
"""논문 스터디 시각 자료 생성기.

study/papers.json 에 논문 한 편을 추가한 뒤 저장소 루트에서
    python3 study/build.py
를 실행하면 아래가 만들어진다(덮어씀).
  - study/svg/<id>.svg   : GitHub 노트 맨 위에 넣는 "한눈에 보기" 그림
  - study/<id>.html      : GitHub Pages 용 논문별 시각 페이지
  - study/index.html     : 모든 논문 목록 페이지
노트 맨 위(제목 바로 아래)에는 다음 두 줄을 넣는다(경로 깊이에 맞게 ../ 조정).
  ![한눈에 보기](../study/svg/<id>.svg)
  > 🔎 [시각 페이지로 보기](https://zika1541.github.io/moonki-study-notes/study/<id>.html)
"""
import html
import json
import os
import unicodedata

ROOT = os.path.dirname(os.path.abspath(__file__))
REPO_URL = "https://github.com/Zika1541/moonki-study-notes/blob/main/"
PAGES_URL = "https://zika1541.github.io/moonki-study-notes/"

LABELS = ["질문", "한 일", "알게 된 것", "말할 수 없는 것"]
TRACK = {"anthropic": "Anthropic 연구", "lab": "연구실 논문"}
FONT = "'Pretendard','Apple SD Gothic Neo','Malgun Gothic','Noto Sans KR','Noto Sans CJK KR',sans-serif"

# 디자인 원칙: 색 없이 검정·회색만, 위계는 글자 크기와 굵기로만. 박스·아이콘·이모지 없음.
INK, MUTE, RULE = "#111111", "#6b6b6b", "#d9d9d9"


def esc(s):
    return html.escape(s, quote=True)


def char_w(c):
    if c == " ":
        return 0.3
    if unicodedata.east_asian_width(c) in ("W", "F") or c == "→":
        return 1.0
    if c.isupper():
        return 0.66
    if c.isdigit():
        return 0.58
    if c in ".,'’\"·:;()!?-/|":
        return 0.34
    return 0.55


def text_w(s, fs):
    return sum(char_w(c) for c in s) * fs


def wrap(s, width, fs):
    lines, cur = [], ""
    for word in s.split(" "):
        cand = word if not cur else cur + " " + word
        if text_w(cand, fs) <= width:
            cur = cand
            continue
        if cur:
            lines.append(cur)
            cur = ""
        while text_w(word, fs) > width:
            i = 1
            while text_w(word[: i + 1], fs) <= width:
                i += 1
            lines.append(word[:i])
            word = word[i:]
        cur = word
    if cur:
        lines.append(cur)
    return lines


def tspans(lines, x, y, lh, fs, fill, weight=400):
    return "\n".join(
        f'<text x="{x}" y="{y + i * lh:.0f}" font-size="{fs}" font-weight="{weight}" fill="{fill}">{esc(ln)}</text>'
        for i, ln in enumerate(lines)
    )


def make_svg(p):
    W, PAD = 1000, 48
    inner = W - 2 * PAD
    out = []
    y = PAD + 14
    meta = f'{TRACK[p["track"]]} · {p["date"]} · {p["where"]}'
    out.append(f'<text x="{PAD}" y="{y}" font-size="15" fill="{MUTE}">{esc(meta)}</text>')
    y += 46
    tl = wrap(p["title"], inner, 30)
    out.append(tspans(tl, PAD, y, 38, 30, INK, 700))
    y += 38 * (len(tl) - 1)
    if p.get("kind"):
        y += 30
        out.append(f'<text x="{PAD}" y="{y}" font-size="16" fill="{MUTE}">{esc(p["kind"])}</text>')
    y += 40
    ll = wrap(p["line"], inner, 19)
    out.append(tspans(ll, PAD, y, 30, 19, INK))
    y += 30 * (len(ll) - 1) + 30
    out.append(f'<line x1="{PAD}" y1="{y}" x2="{W - PAD}" y2="{y}" stroke="{RULE}" stroke-width="1"/>')
    y += 44
    lab_w = 170
    tw = inner - lab_w
    for i, t in enumerate(p["cards"]):
        out.append(f'<text x="{PAD}" y="{y}" font-size="16" font-weight="700" fill="{MUTE}">{i + 1}. {esc(LABELS[i])}</text>')
        tl2 = wrap(t, tw, 18)
        out.append(tspans(tl2, PAD + lab_w, y, 29, 18, INK))
        y += 29 * (len(tl2) - 1) + 44
    y -= 14
    out.append(f'<line x1="{PAD}" y1="{y}" x2="{W - PAD}" y2="{y}" stroke="{RULE}" stroke-width="1"/>')
    y += 42
    fl = wrap(p["flow"], inner, 18)
    out.append(tspans(fl, PAD, y, 29, 18, INK, 700))
    y += 29 * (len(fl) - 1) + PAD
    H = int(y)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
        f'aria-label="{esc(p["title"])} 한눈에 보기">\n<title>{esc(p["title"])} 한눈에 보기</title>\n'
        f'<style>text{{font-family:{FONT};}}</style>\n'
        f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" fill="#ffffff" stroke="{RULE}"/>\n'
        + "\n".join(out) + "\n</svg>\n"
    )


CSS = """
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#141414);--ink:light-dark(#111111,#e8e8e8);--mute:light-dark(#6b6b6b,#9a9a9a);--rule:light-dark(#e2e2e2,#333333)}
*{box-sizing:border-box}
html,body{margin:0}
body{background:var(--bg);color:var(--ink);font:17px/1.8 "Noto Sans KR","Apple SD Gothic Neo","Malgun Gothic",system-ui,sans-serif;word-break:keep-all;overflow-wrap:anywhere}
main{max-width:680px;margin:0 auto;padding:56px 22px 80px}
a{color:inherit;text-underline-offset:3px;text-decoration-thickness:1px}
.meta{color:var(--mute);font-size:14px;margin:0}
h1{font-size:30px;line-height:1.35;font-weight:700;margin:8px 0 0}
.kind{color:var(--mute);font-size:15px;margin:6px 0 0}
.line{font-size:19px;margin:28px 0 0}
hr{border:0;border-top:1px solid var(--rule);margin:36px 0}
dl{margin:0}
dt{font-size:14px;font-weight:700;color:var(--mute);margin-top:24px}
dt:first-child{margin-top:0}
dd{margin:2px 0 0}
.flow{font-weight:700}
.links{font-size:15px;color:var(--mute)}
.links a{margin-right:16px}
.back{font-size:14px;color:var(--mute);text-decoration:none}
ol.list{list-style:none;padding:0;margin:0}
ol.list li{padding:22px 0;border-top:1px solid var(--rule)}
ol.list li:last-child{border-bottom:1px solid var(--rule)}
ol.list a{font-size:19px;font-weight:700;text-decoration:none}
ol.list a:hover{text-decoration:underline}
ol.list p{margin:4px 0 0}
h2{font-size:20px;font-weight:700;margin:48px 0 12px}
h2 small{font-size:14px;font-weight:400;color:var(--mute);margin-left:6px}
"""

HEAD = """<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;700&display=swap" rel="stylesheet">
<style>{css}</style>
</head>
"""


def make_page(p):
    items = "\n".join(f"<dt>{i + 1}. {esc(LABELS[i])}</dt><dd>{esc(t)}</dd>" for i, t in enumerate(p["cards"]))
    links = [f'<a href="{REPO_URL}{esc(p["note"])}">정리 노트</a>']
    if p.get("extra"):
        links.append(f'<a href="{esc(p["extra"]["href"])}">{esc(p["extra"]["label"])}</a>')
    links.append(f'<a href="{esc(p["source"])}">원문</a>')
    if p.get("learning"):
        links.append(f'<a href="{REPO_URL}{esc(p["learning"])}">학습 과정 분석</a>')
    kind = f'<p class="kind">{esc(p["kind"])}</p>' if p.get("kind") else ""
    return (
        HEAD.format(title=esc(p["title"]), desc=esc(p["line"]), css=CSS)
        + f"""<body>
<main>
<a class="back" href="./">← 목록</a>
<p class="meta" style="margin-top:28px">{esc(TRACK[p['track']])} · {esc(p['date'])} · {esc(p['where'])}</p>
<h1>{esc(p['title'])}</h1>
{kind}
<p class="line">{esc(p['line'])}</p>
<hr>
<dl>
{items}
</dl>
<hr>
<p class="flow">{esc(p['flow'])}</p>
<hr>
<p class="links">{''.join(links)}</p>
</main>
</body>
</html>
"""
    )


def make_index(papers):
    def items(track):
        ps = sorted([p for p in papers if p["track"] == track], key=lambda p: p["date"], reverse=True)
        out = [
            f'<li><p class="meta">{esc(p["date"])} · {esc(p["where"])}</p>'
            f'<a href="{esc(p["id"])}.html">{esc(p["title"])}</a>'
            f'<p>{esc(p["flow"])}</p></li>'
            for p in ps
        ]
        return "\n".join(out), len(ps)

    an, n_an = items("anthropic")
    lab, n_lab = items("lab")
    return (
        HEAD.format(title="논문 스터디", desc="매일 공부한 논문을 한 장씩 정리한 목록", css=CSS)
        + f"""<body>
<main>
<a class="back" href="../">← 손으로 쓴 공부 노트</a>
<h1 style="margin-top:28px">논문 스터디</h1>
<p class="meta" style="margin-top:8px">질문 → 한 일 → 알게 된 것 → 말할 수 없는 것</p>
<h2>Anthropic 연구 <small>{n_an}편</small></h2>
<ol class="list">
{an}
</ol>
<h2>연구실 논문 <small>{n_lab}편</small></h2>
<ol class="list">
{lab}
</ol>
<p class="meta" style="margin-top:40px"><a href="https://github.com/Zika1541/moonki-study-notes">GitHub 저장소</a></p>
</main>
</body>
</html>
"""
    )


def main():
    papers = json.load(open(os.path.join(ROOT, "papers.json"), encoding="utf-8"))
    os.makedirs(os.path.join(ROOT, "svg"), exist_ok=True)
    for p in papers:
        assert len(p["cards"]) == 4, p["id"]
        with open(os.path.join(ROOT, "svg", p["id"] + ".svg"), "w", encoding="utf-8") as f:
            f.write(make_svg(p))
        with open(os.path.join(ROOT, p["id"] + ".html"), "w", encoding="utf-8") as f:
            f.write(make_page(p))
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(make_index(papers))
    print(f"{len(papers)}편 생성 완료")


if __name__ == "__main__":
    main()
