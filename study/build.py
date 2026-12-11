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

LABELS = ["이 논문이 답하려는 질문", "그래서 한 일", "알게 된 것", "이 논문으로 말할 수 없는 것"]
SHORT = ["질문", "한 일", "알게 된 것", "말할 수 없는 것"]
TRACK = {
    "anthropic": ("Anthropic 연구", "#b8552f"),
    "lab": ("연구실 논문", "#2a4560"),
}
FONT = "'Pretendard','Apple SD Gothic Neo','Malgun Gothic','Noto Sans KR','Noto Sans CJK KR',sans-serif"

INK, MUTE, CARD, LINE = "#16121c", "#5d5666", "#f5f2f8", "#ddd6e4"
ACC, ACCS, OK, OKS = "#e2432f", "#ffe6e2", "#0f8a5f", "#e2f6ee"
CARD_FILL = [CARD, CARD, OKS, ACCS]
CARD_HEAD = [INK, INK, OK, ACC]


def esc(s):
    return html.escape(s, quote=True)


def char_w(c):
    if c == " ":
        return 0.3
    if unicodedata.east_asian_width(c) in ("W", "F"):
        return 1.0
    if c in "→":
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
        # 한 단어가 너무 길면 글자 단위로 자른다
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
    out = []
    for i, ln in enumerate(lines):
        out.append(
            f'<text x="{x}" y="{y + i * lh:.0f}" font-size="{fs}" font-weight="{weight}" fill="{fill}">{esc(ln)}</text>'
        )
    return "\n".join(out)


def make_svg(p):
    W, PAD = 1200, 40
    inner = W - 2 * PAD
    parts = []
    y = PAD + 8
    label, color = TRACK[p["track"]]
    pill_w = text_w(label, 16) + 28
    parts.append(f'<rect x="{PAD}" y="{y}" width="{pill_w:.0f}" height="30" rx="15" fill="{color}"/>')
    parts.append(f'<text x="{PAD + 14}" y="{y + 21}" font-size="16" font-weight="700" fill="#fff">{esc(label)}</text>')
    parts.append(
        f'<text x="{PAD + pill_w + 14:.0f}" y="{y + 21}" font-size="16" fill="{MUTE}">{esc(p["date"] + " · " + p["where"])}</text>'
    )
    y += 30 + 44
    tl = wrap(p["title"], inner, 36)
    parts.append(tspans(tl, PAD, y, 44, 36, INK, 800))
    y += 44 * (len(tl) - 1) + 14
    if p.get("kind"):
        y += 26
        parts.append(f'<text x="{PAD}" y="{y}" font-size="17" font-weight="700" fill="{ACC}">⚠ {esc(p["kind"])}</text>')
        y += 8
    y += 34
    ll = wrap("“" + p["line"] + "”", inner - 20, 20)
    box_h = 31 * len(ll) + 20
    parts.append(f'<rect x="{PAD}" y="{y - 26}" width="4" height="{box_h}" rx="2" fill="{color}"/>')
    parts.append(tspans(ll, PAD + 20, y, 31, 20, MUTE))
    y += 31 * (len(ll) - 1) + 40

    gap = 30
    cw = (inner - 3 * gap) / 4
    fs, lh = 19, 28
    wrapped = [wrap(t, cw - 30, fs) for t in p["cards"]]
    ch = 64 + lh * max(len(w) for w in wrapped) + 14
    for i, w in enumerate(wrapped):
        x = PAD + i * (cw + gap)
        stroke = f' stroke="{ACC}" stroke-width="2"' if i == 3 else ""
        parts.append(f'<rect x="{x:.0f}" y="{y}" width="{cw:.0f}" height="{ch}" rx="16" fill="{CARD_FILL[i]}"{stroke}/>')
        parts.append(f'<circle cx="{x + 30:.0f}" cy="{y + 30}" r="14" fill="{CARD_HEAD[i]}"/>')
        parts.append(
            f'<text x="{x + 30:.0f}" y="{y + 36}" font-size="16" font-weight="700" fill="#fff" text-anchor="middle">{i + 1}</text>'
        )
        parts.append(
            f'<text x="{x + 52:.0f}" y="{y + 36}" font-size="19" font-weight="800" fill="{CARD_HEAD[i]}">{esc(SHORT[i])}</text>'
        )
        parts.append(tspans(w, round(x + 16), y + 74, lh, fs, INK))
        if i < 3:
            ax = x + cw + 8
            ay = y + ch / 2
            parts.append(
                f'<path d="M{ax:.0f} {ay - 9:.0f} L{ax + 13:.0f} {ay:.0f} L{ax:.0f} {ay + 9:.0f}" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
            )
    y += ch + 26

    fl = wrap(p["flow"], inner - 48, 20)
    fh = 31 * len(fl) + 30
    parts.append(f'<rect x="{PAD}" y="{y}" width="{inner}" height="{fh}" rx="14" fill="{INK}"/>')
    parts.append(tspans(fl, PAD + 24, y + 37, 31, 20, "#ffffff", 700))
    y += fh + PAD

    H = int(y)
    body = "\n".join(parts)
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
        f'aria-label="{esc(p["title"])} 한눈에 보기">\n'
        f'<title>{esc(p["title"])} 한눈에 보기</title>\n'
        f'<style>text{{font-family:{FONT};}}</style>\n'
        f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="22" fill="#ffffff" stroke="{LINE}" stroke-width="2"/>\n'
        f"{body}\n</svg>\n"
    )


CSS = """
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#121016);--ink:light-dark(#16121c,#f3eff7);--mute:light-dark(#5d5666,#b3abbd);--card:light-dark(#f5f2f8,#1e1a25);--line:light-dark(#ddd6e4,#3a3344);--acc:#e2432f;--accs:light-dark(#ffe6e2,#3a1915);--ok:light-dark(#0f8a5f,#4fd39d);--oks:light-dark(#e2f6ee,#123026);--an:#b8552f;--lab:light-dark(#2a4560,#8fb0d4)}
*{box-sizing:border-box;min-width:0}
html,body{margin:0}
body{background:var(--bg);color:var(--ink);font:16px/1.65 "Noto Sans KR",system-ui,sans-serif;word-break:keep-all;overflow-wrap:anywhere}
a{color:inherit}
.band{padding:clamp(22px,4vw,52px) max(5vw,16px)}
.wrap{max-width:1180px;margin:0 auto}
h1,h2,h3,.disp{font-family:"Do Hyeon","Noto Sans KR",sans-serif;font-weight:400;line-height:1.15;margin:0;text-wrap:balance}
h1{font-size:clamp(30px,4.6vw,48px)}
h2{font-size:clamp(24px,3vw,32px);margin:0 0 14px}
.pill{display:inline-block;color:#fff;border-radius:99px;padding:2px 12px;font-size:14px;font-weight:700}
.pill.anthropic{background:var(--an)}.pill.lab{background:var(--lab);color:var(--bg)}
.meta{color:var(--mute);font-size:15px;margin-left:8px}
.kind{color:var(--acc);font-weight:700;margin:10px 0 0}
.line{border-left:4px solid var(--an);padding:4px 0 4px 16px;color:var(--mute);font-size:18px;margin:18px 0 0;max-width:52em}
.lab .line{border-color:var(--lab)}
.cards{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:28px;margin-top:28px}
.card{background:var(--card);border-radius:16px;padding:16px 16px 18px;position:relative}
.card h3{font-size:22px;margin-bottom:6px;display:flex;align-items:center;gap:8px}
.card h3 i{font-style:normal;font-family:"Noto Sans KR",sans-serif;font-size:14px;font-weight:700;width:26px;height:26px;border-radius:50%;display:inline-grid;place-items:center;background:var(--ink);color:var(--bg)}
.card small{display:block;color:var(--mute);font-size:13px;margin-bottom:4px}
.card.c3{background:var(--oks)}.card.c3 h3{color:var(--ok)}.card.c3 h3 i{background:var(--ok)}
.card.c4{background:var(--accs);outline:2px solid var(--acc)}.card.c4 h3{color:var(--acc)}.card.c4 h3 i{background:var(--acc);color:#fff}
.card:not(:last-child)::after{content:"";position:absolute;top:50%;right:-21px;width:12px;height:12px;border-top:3px solid var(--ink);border-right:3px solid var(--ink);transform:translateY(-50%) rotate(45deg)}
.flow{background:var(--ink);color:var(--bg)}
.flow p{font-family:"Do Hyeon",sans-serif;font-size:clamp(21px,2.8vw,28px);line-height:1.4;margin:0}
.links{display:flex;flex-wrap:wrap;gap:10px;margin-top:6px}
.links a{display:inline-block;border:2px solid var(--line);border-radius:12px;padding:8px 14px;text-decoration:none;font-weight:700}
.links a.main{border-color:var(--ink)}
.back{font-size:14px;color:var(--mute);text-decoration:none}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(340px,1fr));gap:20px}
.item{display:block;text-decoration:none;border:2px solid var(--line);border-radius:16px;overflow:hidden;background:var(--bg)}
.item:hover{border-color:var(--ink)}
.item img{display:block;width:100%;height:auto;background:#fff}
.item div{padding:12px 14px}
.item b{display:block;font-size:17px;line-height:1.35}
.item span{color:var(--mute);font-size:14px}
.sec{margin-top:34px}
.sec h2 small{font-family:"Noto Sans KR",sans-serif;font-size:15px;color:var(--mute);margin-left:8px}
.foot{font-size:13px;color:var(--mute)}
@media(max-width:860px){.cards{grid-template-columns:repeat(2,minmax(0,1fr));row-gap:28px}.card:nth-child(2)::after{display:none}}
@media(max-width:560px){.cards{grid-template-columns:minmax(0,1fr)}.card:not(:last-child)::after{display:block;top:auto;bottom:-22px;right:auto;left:28px;transform:rotate(135deg)}}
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
<link href="https://fonts.googleapis.com/css2?family=Do+Hyeon&family=Noto+Sans+KR:wght@400;700&display=swap" rel="stylesheet">
<style>{css}</style>
</head>
"""


def make_page(p):
    label, _ = TRACK[p["track"]]
    cards = "\n".join(
        f'<div class="card c{i + 1}"><h3><i>{i + 1}</i>{esc(SHORT[i])}</h3><small>{esc(LABELS[i])}</small>{esc(t)}</div>'
        for i, t in enumerate(p["cards"])
    )
    links = [f'<a class="main" href="{REPO_URL}{esc(p["note"])}">📒 정리 노트 (GitHub)</a>']
    if p.get("extra"):
        links.append(f'<a href="{esc(p["extra"]["href"])}">🎨 {esc(p["extra"]["label"])}</a>')
    links.append(f'<a href="{esc(p["source"])}">📄 원문</a>')
    if p.get("learning"):
        links.append(f'<a href="{REPO_URL}{esc(p["learning"])}">🧠 학습 과정 분석</a>')
    kind = f'<p class="kind">⚠ {esc(p["kind"])}</p>' if p.get("kind") else ""
    return (
        HEAD.format(title=esc(p["title"]) + " · 한눈에", desc=esc(p["line"]), css=CSS)
        + f"""<body class="{p['track']}">
<section class="band">
 <div class="wrap">
  <a class="back" href="./">← 논문 스터디 한눈에 보기</a>
  <p style="margin:14px 0 10px"><span class="pill {p['track']}">{esc(label)}</span><span class="meta">{esc(p['date'])} · {esc(p['where'])}</span></p>
  <h1>{esc(p['title'])}</h1>
  {kind}
  <p class="line">{esc(p['line'])}</p>
  <div class="cards">
{cards}
  </div>
 </div>
</section>
<section class="band flow">
 <div class="wrap"><p>{esc(p['flow'])}</p></div>
</section>
<section class="band">
 <div class="wrap">
  <h2>더 보기</h2>
  <div class="links">{''.join(links)}</div>
  <p class="foot" style="margin-top:18px">공부한 날 {esc(p['date'])}. 숫자 세부는 정리 노트에 있어요.</p>
 </div>
</section>
</body>
</html>
"""
    )


def make_index(papers):
    def items(track):
        ps = sorted([p for p in papers if p["track"] == track], key=lambda p: p["date"], reverse=True)
        out = []
        for p in ps:
            out.append(
                f'<a class="item" href="{esc(p["id"])}.html"><img src="svg/{esc(p["id"])}.svg" alt="{esc(p["title"])} 한눈에 보기" loading="lazy">'
                f'<div><span>{esc(p["date"])} · {esc(p["where"])}</span><b>{esc(p["title"])}</b></div></a>'
            )
        return "\n".join(out), len(ps)

    an, n_an = items("anthropic")
    lab, n_lab = items("lab")
    return (
        HEAD.format(title="논문 스터디 한눈에 보기", desc="매일 공부한 논문을 그림 한 장씩으로 모은 목록", css=CSS)
        + f"""<body>
<section class="band">
 <div class="wrap">
  <a class="back" href="../">← 손으로 쓴 공부 노트</a>
  <h1 style="margin-top:12px">논문 스터디 한눈에 보기</h1>
  <p class="line">매일 공부한 논문을 그림 한 장으로 남겨요. 질문 → 한 일 → 알게 된 것 → 말할 수 없는 것. 그림을 누르면 논문별 페이지가 열려요.</p>
  <div class="sec"><h2>Anthropic 연구 <small>오전 · {n_an}편</small></h2><div class="grid">
{an}
  </div></div>
  <div class="sec"><h2>연구실 논문 <small>오후 · {n_lab}편</small></h2><div class="grid">
{lab}
  </div></div>
  <p class="foot" style="margin-top:28px">원본 노트: <a href="https://github.com/Zika1541/moonki-study-notes">GitHub 저장소</a></p>
 </div>
</section>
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
