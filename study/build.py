#!/usr/bin/env python3
"""논문 스터디 시각 자료 생성기.

study/papers.json 에 논문 한 편을 추가한 뒤 저장소 루트에서
    python3 study/build.py
를 실행하면 아래가 만들어진다(덮어씀).
  - study/index.html     : 모든 논문 목록 페이지(제목을 누르면 그 논문의 서문 판으로 감)
  - study/<id>.html      : 서문 판. 훈민정음 세종 서문 짜임(현실·문제·까닭·한 일·결과 + 한계)으로
                           논문을 다섯 마디로 줄인 한 장. 아래에 GitHub 노트·깨달음·원문 링크.
논문별 페이지는 노트를 되풀이하던 옛 한 장 페이지를 12-13에 폐지했고, 같은 날 사용자 요청으로
서문 판만 논문별 페이지로 허용했다. 짜임 규칙은 study/SEOMUN.md.
노트(.md)에는 아무것도 넣지 않는다. 노트 맨 위 요약 그림(SVG)은 본문과 중복이라
사용자 요청(2026-12-13)으로 폐지했다. 시각 자료·깨달음 규칙은 스터디 공통 지침 H절.
"""
import html
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
REPO_URL = "https://github.com/Zika1541/moonki-study-notes/blob/main/"
PAGES_URL = "https://zika1541.github.io/moonki-study-notes/"

LABELS = ["질문", "한 일", "알게 된 것", "말할 수 없는 것"]
TRACK = {"anthropic": "Anthropic 연구", "lab": "연구실 논문"}
FONT = "'Pretendard','Apple SD Gothic Neo','Malgun Gothic','Noto Sans KR','Noto Sans CJK KR',sans-serif"

# 디자인 원칙: 색 없이 검정·회색만, 위계는 글자 크기와 굵기로만. 박스·아이콘·이모지 없음.


def esc(s):
    return html.escape(s, quote=True)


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
.top{display:grid;grid-template-columns:1fr auto;gap:8px 28px;align-items:start;margin-top:10px}
.top h1{font-size:22px;line-height:1.4;margin:0}
.kw{list-style:none;padding:0;margin:3px 0 0;font-size:13px;color:var(--mute);line-height:1.7;text-align:right}
figure{margin:32px 0 0}
.poster{display:grid;grid-template-columns:auto 1fr;gap:0 22px;margin-top:30px}
.vt{writing-mode:vertical-rl;text-orientation:sideways;transform:rotate(180deg);font-size:60px;line-height:1.05;font-weight:700;letter-spacing:-.03em;margin:0;white-space:nowrap}
.pinfo{font-size:13px;line-height:1.6;align-self:start;padding-top:2px}
.pinfo b{display:block;font-size:14px;margin-bottom:14px}
.pinfo p{margin:0 0 14px}
.pinfo .m{color:var(--mute)}
.pimg{grid-column:1/-1;margin-top:26px}
.pimg img{display:block;width:100%;height:auto;filter:grayscale(1)}
figcaption{font-size:12px;color:var(--mute);margin-top:8px}
ol.list li.has-th{display:grid;grid-template-columns:1fr 168px;gap:0 24px;align-items:center}
.th{display:block;color:var(--ink);opacity:.9}
.seomun{margin:36px 0 0}
.seomun p{display:grid;grid-template-columns:4.2em 1fr;gap:0 12px;margin:0 0 10px;font-size:19px;line-height:1.75}
.seomun p span{font-size:13px;color:var(--mute);padding-top:5px}
.seomun p.last{margin-top:26px}
ul.more{list-style:none;padding:0;margin:0}
ul.more li{margin:0 0 8px}
@media (max-width:560px){.top{grid-template-columns:1fr}.kw{text-align:left}.kw li{display:inline;margin-right:10px}ol.list li.has-th{grid-template-columns:1fr 92px;gap:0 14px}}
@media (max-width:480px){.seomun p{grid-template-columns:1fr}.seomun p span{padding-top:0}}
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


def make_index(papers):
    def items(track):
        ps = sorted([p for p in papers if p["track"] == track], key=lambda p: p["date"], reverse=True)
        out = []
        for p in ps:
            th = (f'<img src="img/{esc(p["id"])}.jpg" alt="" style="display:block;width:100%;height:auto">'
                  if os.path.exists(os.path.join(ROOT, "img", p["id"] + ".jpg")) else fig(p["id"] + "-thumb"))
            body = (f'<p class="meta">{esc(p["date"])} · {esc(p["where"])}</p>'
                    f'<a href="{esc(p["id"])}.html">{esc(p["title"])}</a>'
                    f'<p>{esc(p["flow"])}</p>')
            if th:
                out.append(f'<li class="has-th"><div>{body}</div><a class="th" href="{esc(p["id"])}.html" aria-label="{esc(p["title"])}">{th}</a></li>')
            else:
                out.append(f'<li>{body}</li>')
        return "\n".join(out), len(ps)

    an, n_an = items("anthropic")
    lab, n_lab = items("lab")
    return (
        HEAD.format(title="논문 스터디", desc="매일 공부한 논문을 한 장씩 정리한 목록", css=CSS)
        + f"""<body>
<main>
<a class="back" href="../">← 손으로 쓴 공부 노트</a>
<h1 style="margin-top:28px">논문 스터디</h1>
<p class="meta" style="margin-top:8px">제목을 누르면 훈민정음 서문 짜임으로 줄인 다섯 마디가 열리고, 그 아래에서 노트로 넘어갈 수 있다.</p>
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


MADI = ["현실", "문제", "까닭", "한 일", "결과"]


def fig(name):
    """study/fig/<name>.svg 를 그대로 끼워 넣는다(currentColor·--mute로 밝은/어두운 화면 모두 대응)."""
    path = os.path.join(ROOT, "fig", name + ".svg")
    return open(path, encoding="utf-8").read() if os.path.exists(path) else ""


def make_page(p):
    s = p["seomun"]
    lines = "\n".join(f'<p><span>{MADI[i]}</span>{esc(t)}</p>' for i, t in enumerate(s["madi"]))
    more = [("정리 노트", REPO_URL + p["note"])]
    if p.get("insights"):
        more.append(("공부 후 깨달음", REPO_URL + p["insights"]))
    if p.get("extra"):
        more.append((p["extra"]["label"], p["extra"]["href"]))
    if p.get("learning"):
        more.append(("학습 과정 분석", REPO_URL + p["learning"]))
    more.append(("원문", p["source"]))
    more_html = "\n".join(f'<li><a href="{esc(h)}">{esc(l)}</a></li>' for l, h in more)
    kind = f'<p class="kind">{esc(p["kind"])}</p>' if p.get("kind") else ""
    kw = "".join(f"<li>{esc(k)}</li>" for k in p.get("keywords", []))
    f = fig(p["id"])
    img = os.path.join(ROOT, "img", p["id"] + ".jpg")
    if p.get("poster_title"):
        pic = f'<img src="img/{esc(p["id"])}.jpg" alt="">' if os.path.exists(img) else f
        kwp = "<br>".join(esc(k) for k in p.get("keywords", []))
        cap = f'<figcaption>{esc(p["fig_caption"])}</figcaption>' if p.get("fig_caption") and not os.path.exists(img) else ""
        poster = (f'<section class="poster"><h1 class="vt">{esc(p["poster_title"])}</h1>'
                  f'<div class="pinfo"><b>{esc(p["title"])}</b><p>{kwp}</p>'
                  f'<p class="m">{esc(p["date"])} 공부<br>{esc(p["where"])}</p></div>'
                  f'<figure class="pimg">{pic}{cap}</figure></section>')
    else:
        poster = ""
    if os.path.exists(img):
        f = f'<img src="img/{esc(p["id"])}.jpg" alt="{esc(p.get("img_alt", ""))}" style="display:block;width:100%;height:auto">'
        p = dict(p, fig_caption=p.get("img_caption", "AI로 만든 이미지"))
    figure = (f'<figure>{f}' + (f'<figcaption>{esc(p["fig_caption"])}</figcaption>' if p.get("fig_caption") else "") + '</figure>') if f else ""
    return (
        HEAD.format(title=esc(p["title"]), desc=esc(s["madi"][0]), css=CSS)
        + f"""<body>
<main>
<a class="back" href="./">← 논문 스터디</a>
{poster or f'''<p class="meta" style="margin-top:28px">{esc(p["date"])} · {esc(p["where"])}</p>
<div class="top"><h1>{esc(p["title"])}</h1><ul class="kw">{kw}</ul></div>'''}
{kind}
{"" if poster else figure}
<div class="seomun">
{lines}
<p class="last"><span>한계</span>{esc(s["hangye"])}</p>
</div>
<hr>
<p class="meta" style="margin-bottom:10px">더 보기</p>
<ul class="more">
{more_html}
</ul>
<p class="meta" style="margin-top:40px">짜임: <a href="{REPO_URL}study/SEOMUN.md">훈민정음 세종 서문 54자</a></p>
</main>
</body>
</html>
"""
    )


def main():
    papers = json.load(open(os.path.join(ROOT, "papers.json"), encoding="utf-8"))
    for p in papers:
        assert len(p["cards"]) == 4, p["id"]
        assert len(p["seomun"]["madi"]) == 5 and p["seomun"]["hangye"], p["id"]
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(make_index(papers))
    for p in papers:
        with open(os.path.join(ROOT, p["id"] + ".html"), "w", encoding="utf-8") as f:
            f.write(make_page(p))
    print(f"{len(papers)}편 생성 완료")


if __name__ == "__main__":
    main()
