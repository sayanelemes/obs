---
type: daily
day: 36
title: "SQL Injection Basics"
phase: "03 Web Pentesting"
week: 8
priority: core-20
minutes: 40
room: "SQL Injection"
done: false
english: false
date: 
tags:
  - pentesting/daily
  - pentesting
---

# Занятие 36 — SQL Injection Basics

> [!abstract] Тема
> **Причины SQL Injection** · ~40 мин · ⭐ Core

## 1. Английский · 5 мин
- **injection** — инъекция, внедрение
- **query** — запрос (к базе)
- **concatenate** — склеить строки
- **parameter** — параметр
- **vulnerable** — уязвимый

Прочитай вслух: *The query is vulnerable because user input is concatenated into it.*

## 2. Источник · 10 мин
⭐ [portswigger.net](https://portswigger.net/web-security/sql-injection)

## 3. Практика · 25 мин
Пройди вводную SQLi-лабораторию PortSwigger.

> [!example] Или комната TryHackMe: [SQL Injection](https://tryhackme.com/room/sqlinjectionlm)
> Пройди её вместо задания выше и добавь в [[Rooms]] строку `- [x] SQL Injection — ДД.ММ.ГГГГ`. Занятие засчитается само.

**Готово, когда:** Объяснение причины SQLi и безопасного исправления.

*Главный день: доведи практику до результата, даже если источник читал бегло.*

## 4. Заметка · 2 мин
- **Понял:** 
- **Сложно:** 
- **Команда / слово:** 

Поставь галочку `done` в свойствах заметки, и занятие засчитано.

## 5. Английский отдельно · 20–30 мин
С 22 декабря. Урок дня из канала «английский» и задание по дню недели из [[English Plan]]. Можно сделать в другое время дня. Когда сделал, поставь галочку `english` в свойствах.

> [!note]- Цель и дополнительные материалы (по желанию)
> Небезопасная конкатенация SQL, контекст параметров и последствия.
>
> - [portswigger.net](https://portswigger.net/web-security/all-labs#sql-injection)

← [[Day 35 - Recon Review|Занятие 35]] · [[Week 08 Review|Неделя 08]] · [[Day 37 - SQLi Error and UNION Concepts|Занятие 37]] →
