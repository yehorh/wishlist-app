# WishList · портфоліо

Індивідуальний проєкт · [Репозиторій](../README.md) · Python, Flask, SQLite. Умовний UPDATE усуває проміжок між перевіркою доступності та записом. Окрема сесія власника обмежує редагування.

## Команда

| Учасник | Роль |
|---|---|
| Yehor Hryshenchuk | Аналітик, розробник, тестувальник |

## Репозиторій

GitHub — https://github.com/yehorh/wishlist-app

[![CI](https://github.com/yehorh/wishlist-app/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/yehorh/wishlist-app/actions/workflows/ci.yml)

## Матеріали за лабораторними роботами

| ЛР | Матеріал | Допомога ШІ у локальній версії |
|---|---|---|
|1|[Бриф](brief.docx), [бачення](vision.docx), [специфікація](spec-v0.1.docx), [команда](team.docx)|Структура і межі|
|2|[SRS та історії](SRS.docx)|Сценарії приймання|
|3|[План](project_plan.docx), [Гант](diagrams/gantt.png)|Оцінка і ризики|
|4|[BPMN](diagrams/reservation.png)|Перевірка гілок|
|5|[Use Case](diagrams/use_case.png), [Class](diagrams/class.png), [Sequence](diagrams/sequence_reservation.png)|Генерація моделей|
|6|[Контролер](../app.py), [сховище](../store.py)|Код і перевірка ID|
|7|[Метрики](metrics.md)|Аналіз та рефакторинг|
|8|[План](test_plan.docx), [тести](../tests/)|Генерація тестів|
|9|[CI](../.github/workflows/ci.yml), [запуск](../DEPLOY.md)|Workflow і перевірка конфігурації|

## Перевірка результатів на GitHub

| Етап | Посилання |
|---|---|
| Вимоги та план | [Issues](https://github.com/yehorh/wishlist-app/issues?q=is%3Aissue) · [Дошка Projects](https://github.com/users/yehorh/projects/1) |
| US-005 | [Злитий PR](https://github.com/yehorh/wishlist-app/pull/9) · [Історія комітів](https://github.com/yehorh/wishlist-app/commits/main) |
| Рефакторинг | [PR](https://github.com/yehorh/wishlist-app/pull/10) · [Код до змін](https://github.com/yehorh/wishlist-app/blob/5504213/app.py) · [Код після змін](https://github.com/yehorh/wishlist-app/blob/affeead/app.py) |
| CI | [Успішний запуск Actions](https://github.com/yehorh/wishlist-app/actions/workflows/ci.yml) · [Checks тестового PR](https://github.com/yehorh/wishlist-app/pull/12/checks) |
