#!/usr/bin/env python3
"""Собирает index.html из занятий хранилища. Запускается сам из pentest-progress.py --update."""
import datetime as dt
import html
import importlib.util
import os
import re
from urllib.parse import quote

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location(
    "progress", os.path.join(HERE, "..", "progress-widget", "pentest-progress.py"))
progress = importlib.util.module_from_spec(spec)
spec.loader.exec_module(progress)

REPO = "https://github.com/sayanelemes/obs/blob/main/"
e = html.escape


def plain(md):
    """Markdown строки занятия -> безопасный HTML (ссылки и выделение не нужны)."""
    md = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", md)
    return e(re.sub(r"[*`]", "", md).strip())


def lessons(vault):
    folder = os.path.join(vault, "02 Daily")
    out = []
    for name in os.listdir(folder):
        if not name.endswith(".md"):
            continue
        with open(os.path.join(folder, name), encoding="utf-8") as f:
            t = f.read()
        front = lambda key: progress.front(t, key) or ""
        if not front("day").isdigit():
            continue
        topic = re.search(r"^> \*\*(.+?)\*\* · ", t, re.M)
        task = re.search(r"^## 3\. .*\n(.+)", t, re.M)
        ready = re.search(r"^\*\*Готово, когда:\*\* (.+)", t, re.M)
        room = re.search(r"\]\((https://tryhackme\.com/room/[\w-]+)\)\n> Пройди", t)
        out.append({
            "day": int(front("day")), "title": front("title"), "stage": front("phase")[:2],
            "core": front("priority") == "core-20", "minutes": front("minutes"),
            "done": front("done") == "true", "date": progress.parse_date(front("date")),
            "room": front("room"), "room_url": room.group(1) if room else "",
            "topic": topic.group(1) if topic else "", "task": task.group(1) if task else "",
            "ready": ready.group(1) if ready else "", "url": REPO + quote("02 Daily/" + name),
        })
    return sorted(out, key=lambda d: d["day"])


def next_block(days):
    d = next((d for d in days if not d["done"]), None)
    if not d:
        return "<h2>Все 90 занятий пройдены</h2>\n<p>Таблица ниже остаётся архивом: из неё открывается любое занятие.</p>"
    lesson = f'<a class="key" href="{d["url"]}">Открыть занятие</a>'
    if d["room"] and d["room_url"]:
        actions = (f'<a class="key key--primary" href="{e(d["room_url"])}">Открыть комнату</a>\n{lesson}')
        room = f'<div><dt>Комната</dt><dd>{e(d["room"])}</dd></div>\n'
    else:
        actions, room = lesson.replace('class="key"', 'class="key key--primary"'), ""
    return f"""<h2>Следующее занятие: {e(d["title"])}</h2>
<p class="lead">{plain(d["topic"])}</p>
<dl class="facts">
<div><dt>Номер</dt><dd class="num">{d["day"]}</dd></div>
<div><dt>Время</dt><dd class="num">{e(d["minutes"])}&nbsp;минут</dd></div>
{room}<div><dt>Задание</dt><dd>{plain(d["task"])}</dd></div>
<div><dt>Готово, когда есть</dt><dd>{plain(d["ready"])}</dd></div>
</dl>
<p class="actions">{actions}</p>"""


def stats_block(s, days):
    dates = " ".join(sorted(str(d["date"]) for d in days if d["done"] and d["date"]))
    return f"""<dl class="stats" data-dates="{dates}" data-goal="{s["week_goal"]}">
<div><dt>Пройдено</dt><dd class="num">{s["done"]} из {s["total"]}</dd></div>
<div><dt>На этой неделе</dt><dd class="num" data-week>{s["week"]} из {s["week_goal"]}</dd></div>
<div><dt>Серия</dt><dd class="num" data-streak>{progress.plural(s["streak"], "день", "дня", "дней")}</dd></div>
<div><dt>TryHackMe</dt><dd class="num">{progress.plural(s["thm_rooms"], "комната", "комнаты", "комнат")}</dd></div>
<div><dt>Дневник</dt><dd class="num">{progress.plural(s["diary"], "запись", "записи", "записей")}</dd></div>
</dl>"""


def table_block(days):
    out = []
    for key, name, _ in progress.STAGES:
        part = [d for d in days if d["stage"] == key]
        done = sum(d["done"] for d in part)
        out.append(f'<tbody id="stage-{key}">\n<tr class="stage"><th scope="rowgroup" colspan="3">{e(name.split(" ", 1)[1])}</th>'
                   f'<td colspan="2" class="num">{done} из {len(part)}</td></tr>')
        for d in part:
            tags = " ".join(k for k, on in (("done", d["done"]), ("left", not d["done"]),
                                            ("core", d["core"]), ("room", bool(d["room"]))) if on)
            room = f'<a href="{e(d["room_url"])}">{e(d["room"])}</a>' if d["room_url"] else ""
            core = '<span class="core">главное</span>' if d["core"] else ""
            state = ("Пройдено" + (f' {d["date"]:%d.%m.%Y}' if d["date"] else "")) if d["done"] else ""
            out.append(f'<tr data-tags="{tags}"><td class="num day">{d["day"]}</td>'
                       f'<td class="title"><a href="{d["url"]}">{e(d["title"])}</a>{core}</td>'
                       f'<td class="room">{room}</td><td class="num time">{e(d["minutes"])}&nbsp;мин</td>'
                       f'<td class="num state">{state}</td></tr>')
        out.append("</tbody>")
    return "\n".join(out)


def main():
    vault = progress.vault_dir()
    days = lessons(vault)
    with open(os.path.join(HERE, "template.html"), encoding="utf-8") as f:
        page = f.read()
    for key, body in (("next", next_block(days)), ("stats", stats_block(progress.stats(), days)),
                      ("table", table_block(days))):
        page = page.replace("{{" + key + "}}", body)
    path = os.path.join(HERE, "index.html")
    old = ""
    if os.path.isfile(path):
        with open(path, encoding="utf-8") as f:
            old = f.read()
    progress.write_if_changed(path, old, page)


if __name__ == "__main__":
    main()
