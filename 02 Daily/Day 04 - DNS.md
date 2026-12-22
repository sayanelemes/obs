---
type: daily
day: 4
title: "DNS"
phase: "01 Foundation"
week: 1
priority: support-80
minutes: 30
room: "DNS in Detail"
done: false
english: false
date: 
tags:
  - pentesting/daily
  - pentesting
---

# Занятие 04 — DNS

> [!abstract] Тема
> **DNS, записи и resolver** · ~30 мин · Support

## 1. Английский · 5 мин
- **domain** — домен
- **record** — запись
- **resolve** — преобразовать имя в адрес
- **cache** — кеш
- **query** — запрос

Прочитай вслух: *The resolver sends a query and caches the answer for a while.*

## 2. Источник · 8–10 мин
⭐ [www.cloudflare.com](https://www.cloudflare.com/learning/dns/what-is-dns/)

## 3. Практика · 15 мин
Используй dig/nslookup для учебного домена; объясни цепочку DNS-разрешения.

> [!example] Или комната TryHackMe: [DNS in Detail](https://tryhackme.com/room/dnsindetail)
> Пройди её вместо задания выше и добавь в [[Rooms]] строку `- [x] DNS in Detail — ДД.ММ.ГГГГ`. Занятие засчитается само.

**Готово, когда:** Схема DNS и вывод команды без чувствительных данных.

*Обычный день: базовой практики достаточно. Если тема уже понятна, можно закончить раньше.*

## 4. Заметка · 2 мин
- **Понял:** 
- **Сложно:** 
- **Команда / слово:** 

Поставь галочку `done` в свойствах заметки, и занятие засчитано.

## 5. Английский отдельно · 20–30 мин
С 22 декабря. Урок дня из канала «английский» и задание по дню недели из [[English Plan]]. Можно сделать в другое время дня. Когда сделал, поставь галочку `english` в свойствах.

> [!note]- Цель и дополнительные материалы (по желанию)
> A, AAAA, CNAME, MX, TXT, NS; рекурсивный resolver и кеширование.
>
> - [www.netacad.com](https://www.netacad.com/)
> - [Professor Messer's N10-009 Playlist (Оригинал)](https://www.youtube.com/watch?v=k7IOn3TiUc8&list=PLG49S3nxzAnl_tQe3kvnmeMid0mjF8Le8)

← [[Day 03 - IP and Routing|Занятие 03]] · [[Week 01 Review|Неделя 01]] · [[Day 05 - Ports and Protocols|Занятие 05]] →
