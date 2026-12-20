"""study/papers.json 으로 복습용 Anki 덱(.apkg)을 만든다.

쓰는 법: python3 learning/anki/build_anki.py  →  learning/anki/moonki-papers.apkg
새 논문이 papers.json 에 들어간 뒤 다시 돌리면 된다. 카드 id가 고정이라
Anki에 다시 가져와도 복습 기록은 그대로 두고 새 카드만 늘어난다.
"""
import json, os, html
import genanki

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
papers = json.load(open(os.path.join(ROOT, "study", "papers.json"), encoding="utf-8"))
papers.sort(key=lambda p: (p["date"], p["track"]))

CSS = """
.card { font-family: -apple-system, 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif;
        font-size: 19px; line-height: 1.6; color: #111; background: #fff;
        max-width: 640px; margin: 0 auto; padding: 16px; text-align: left; }
.nightMode.card, .night_mode .card { color: #eee; background: #111; }
.meta { font-size: 13px; color: #888; }
.title { font-size: 17px; font-weight: 600; margin: 4px 0 12px; }
.ask { font-size: 22px; font-weight: 700; margin: 12px 0; }
.hint { font-size: 14px; color: #777; }
img { width: 100%; max-width: 640px; border-radius: 4px; }
hr { border: none; border-top: 1px solid #ccc; margin: 16px 0; }
.ans { font-size: 19px; }
.row { margin: 8px 0; } .k { color: #888; font-size: 14px; display: block; }
"""

model = genanki.Model(
    1912191401, "문기 논문 복습",
    fields=[{"name": n} for n in ["Key", "Meta", "Title", "Image", "Ask", "Hint", "Answer"]],
    templates=[{
        "name": "떠올리기",
        "qfmt": '<div class="meta">{{Meta}}</div><div class="title">{{Title}}</div>{{Image}}'
                '<div class="ask">{{Ask}}</div><div class="hint">{{Hint}}</div>',
        "afmt": '{{FrontSide}}<hr id="answer"><div class="ans">{{Answer}}</div>',
    }],
    css=CSS,
)

deck = genanki.Deck(1912191402, "문기 논문 복습")
media = []
SLOTS = [
    ("① 질문", "이 논문이 답하려던 질문은?", "한 문장으로 소리 내어 말해 보고 뒤집기"),
    ("② 한 일", "그래서 무엇을 했나?", "방법의 큰 줄기만. 세부 숫자는 몰라도 됨"),
    ("③ 알게 된 것", "그래서 무엇을 알게 됐나?", "방향(올랐다/내렸다/같았다)과 숫자 하나면 충분"),
    ("④ 말할 수 없는 것", "이 논문으로 말할 수 없는 것은?", "결과를 다시 말하는 칸이 아님. '어디까지만 보였나'를 말하기"),
]

def esc(s): return html.escape(s or "")

for p in papers:
    pid = p["id"]
    track = "오전 Anthropic" if p["track"] == "anthropic" else "오후 연구실"
    meta = f'{p["date"]} · {track}'
    title = esc(p["title"])
    img_path = os.path.join(ROOT, "study", "img", pid + ".jpg")
    img = ""
    if os.path.exists(img_path):
        media.append(img_path)
        img = f'<img src="{pid}.jpg">'
    tags = [p["track"], "d" + p["date"].replace("-", "")]
    sheet_path = os.path.join(ROOT, "study", "onesheet", pid + ".jpg")
    sheet = ""
    if os.path.exists(sheet_path):
        import shutil, tempfile
        tmpd = os.path.join(tempfile.gettempdir(), "anki_media"); os.makedirs(tmpd, exist_ok=True)
        dst = os.path.join(tmpd, pid + "-onesheet.jpg"); shutil.copy(sheet_path, dst); media.append(dst)
        sheet = f'<hr><span class="k">한 장 그림: 장면을 순서대로 따라가며 내 이야기와 맞춰 보기</span><img src="{pid}-onesheet.jpg">'
    c = p["cards"]
    madi = p.get("seomun", {}).get("madi", [])
    hangye = p.get("seomun", {}).get("hangye", "")

    def add(key, image, ask, hint, answer, extra_tag):
        deck.add_note(genanki.Note(
            model=model, fields=[key, meta, title, image, ask, hint, answer],
            guid=genanki.guid_for(pid, key), tags=tags + [extra_tag]))

    # 1) 사진 → 논문 (그림으로 떠올리기)
    if img:
        add("photo", img, "이 사진은 무엇을 보여 주나?", "논문 제목은 위에 있음. 사진 속 대비가 무슨 결과인지 말하기",
            f'<b>{esc(p.get("hannun",""))}</b><div class="row">{esc(p.get("line",""))}</div>', "사진")
    # 2) 카드 4칸, 한 칸씩
    for i, (name, ask, hint) in enumerate(SLOTS):
        add(f"slot{i+1}", "", f"{name} · {ask}", hint, esc(c[i]), f"칸{i+1}")
    # 3) 빈 종이: 전체 흐름을 처음부터 끝까지
    flow = "".join(f'<div class="row">{esc(m)}</div>' for m in madi) or esc(p.get("flow", ""))
    add("whole", img, "빈 종이: 처음부터 끝까지 이야기해 보기",
        "왜 시작했나 → 무엇을 했나 → 무엇이 나왔나 → 어디까지만 말할 수 있나. 막힌 칸을 기억해 두기",
        flow + (f'<div class="row"><b>{esc(hangye)}</b></div>' if hangye else "")
        + f'<hr><span class="k">한 줄 흐름</span>{esc(p.get("flow",""))}' + sheet, "전체")

out = os.path.join(ROOT, "learning", "anki", "moonki-papers.apkg")
genanki.Package(deck, media_files=media).write_to_file(out)
print(out, len(deck.notes), "cards,", len(media), "images")
