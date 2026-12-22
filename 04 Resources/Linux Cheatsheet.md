---
type: cheatsheet
tags: [pentesting, linux]
---

# Linux Cheatsheet (Bandit)

## Файлы и папки
- ls: файлы в папке
- ls -a: + скрытые (имя начинается с точки)
- cd папка / cd .. / cd: зайти / назад / домой
- cat файл: прочитать файл
- help cd: справка по cd

## Хитрые имена
- Имя с "-": cat ./-file или cat -- -file
- Имя с пробелами: cat "имя с пробелами" (или Tab)

## Поиск
- find: ищет во всех папках, даже скрытых
- file ./*: показать тип всех файлов, текст = ASCII text
- du: размер папок
- find . -size 1033c: файлы ровно 1033 байта (c = байты)
- find / -user X -group Y -size Nc: искать по всему серверу с несколькими условиями
- 2>/dev/null: спрятать ошибки (Permission denied)

## SSH
- ssh -p ПОРТ пользователь@адрес
- exit: выйти

## Документация
- Русская документация: https://manpages.debian.org/unstable/manpages-ru/index.html
