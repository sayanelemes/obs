---
type: resource
bandit_level: 9
tags: [pentesting, games]
---

# Учебные игры

Игры идут вместо отдыха, а не вместо 5 занятий в неделю. Пароли уровней и флаги сюда не пиши: репозиторий публичный.

| Игра | Что учит | Когда |
|---|---|---|
| [OverTheWire Bandit](https://overthewire.org/wargames/bandit/) | Linux, терминал, SSH | дни 8–14. К дню 14 пройти уровни 0–5 |
| [OverTheWire Natas](https://overthewire.org/wargames/natas/) | дыры в сайтах | с дня 15 |
| [picoGym](https://play.picoctf.org/practice) | лёгкие задачи CTF | с дня 15 |
| [OWASP Juice Shop](https://github.com/juice-shop/juice-shop) | учебный магазин, ломаешь у себя | день 34 и финальный проект (дни 78–90) |
| Hacknet, Bitburner | игры про хакеров | для отдыха, по желанию |

## Где я сейчас
Bandit: уровни 0–8 пройдены (22.12.2026), следующий bandit9

Команды по уровням:
- 0: ssh -p порт user@host
- 1: cat ./-  (файл с именем "-")
- 2: кавычки для имени с пробелами
- 3: ls -a, find (скрытые файлы)
- 4: file ./*  (найти текстовый файл)
- 5: find -size 1033c
- 6: find / -user -group -size, 2>/dev/null
- 7: grep слово файл
- 8: sort | uniq -u

- **Natas:** —
- **picoGym:** —
- **Juice Shop:** —
