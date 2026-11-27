# drug-label-structurizer (Структурирование инструкций) v0.2.2

> Добросовестно преобразует инструкции к препаратам в 12 модулей по разделам NMPA и проверяемый JSON, с выводом Markdown / HTML / карточка / версия для пациента / сравнение. Все результаты требуют проверки фармацевтом.

![STRUCTURE](https://img.shields.io/badge/STRUCTURE-555555?style=flat-square) ![NMPA](https://img.shields.io/badge/NMPA-1f6feb?style=flat-square) ![SPL](https://img.shields.io/badge/SPL-2da44e?style=flat-square) ![JSON](https://img.shields.io/badge/JSON-8250df?style=flat-square) ![VALIDATION](https://img.shields.io/badge/VALIDATION-d73a49?style=flat-square) ![QA](https://img.shields.io/badge/QA-f66a0a?style=flat-square) ![OFFLINE](https://img.shields.io/badge/OFFLINE-2da44e?style=flat-square) ![OCR](https://img.shields.io/badge/OCR-0f9b8e?style=flat-square) ![MARKDOWN](https://img.shields.io/badge/MARKDOWN-0f9b8e?style=flat-square) ![HTML](https://img.shields.io/badge/HTML-1f6feb?style=flat-square) ![PATIENT](https://img.shields.io/badge/PATIENT-dfb317?style=flat-square) ![CARD](https://img.shields.io/badge/CARD-2da44e?style=flat-square) ![COMPARE](https://img.shields.io/badge/COMPARE-8250df?style=flat-square) ![COMPLIANCE](https://img.shields.io/badge/COMPLIANCE-d73a49?style=flat-square) ![PYTHON](https://img.shields.io/badge/PYTHON-1f6feb?style=flat-square) ![LICENSE](https://img.shields.io/badge/LICENSE-555555?style=flat-square) ![MIT](https://img.shields.io/badge/MIT-1f6feb?style=flat-square)

**Язык / Language:** [中文](README.md) · [English](README_EN.md) · [日本語](README_JA.md) · [한국어](README_KO.md) · [Français](README_FR.md) · [Русский](README_RU.md)

---

## Теги

![Инструкция к препарату](https://img.shields.io/badge/%D0%98%D0%BD%D1%81%D1%82%D1%80%D1%83%D0%BA%D1%86%D0%B8%D1%8F%20%D0%BA%20%D0%BF%D1%80%D0%B5%D0%BF%D0%B0%D1%80%D0%B0%D1%82%D1%83-lightgrey?style=flat-square) ![12 модулей](https://img.shields.io/badge/12%20%D0%BC%D0%BE%D0%B4%D1%83%D0%BB%D0%B5%D0%B9-lightgrey?style=flat-square) ![Разделы NMPA](https://img.shields.io/badge/%D0%A0%D0%B0%D0%B7%D0%B4%D0%B5%D0%BB%D1%8B%20NMPA-lightgrey?style=flat-square) ![FDA SPL](https://img.shields.io/badge/FDA%20SPL-lightgrey?style=flat-square) ![JSON Schema](https://img.shields.io/badge/JSON%20Schema-lightgrey?style=flat-square) ![Происхождение полей](https://img.shields.io/badge/%D0%9F%D1%80%D0%BE%D0%B8%D1%81%D1%85%D0%BE%D0%B6%D0%B4%D0%B5%D0%BD%D0%B8%D0%B5%20%D0%BF%D0%BE%D0%BB%D0%B5%D0%B9-lightgrey?style=flat-square) ![Проверка по оригиналу](https://img.shields.io/badge/%D0%9F%D1%80%D0%BE%D0%B2%D0%B5%D1%80%D0%BA%D0%B0%20%D0%BF%D0%BE%20%D0%BE%D1%80%D0%B8%D0%B3%D0%B8%D0%BD%D0%B0%D0%BB%D1%83-lightgrey?style=flat-square) ![Краткая версия](https://img.shields.io/badge/%D0%9A%D1%80%D0%B0%D1%82%D0%BA%D0%B0%D1%8F%20%D0%B2%D0%B5%D1%80%D1%81%D0%B8%D1%8F-lightgrey?style=flat-square) ![Полная версия](https://img.shields.io/badge/%D0%9F%D0%BE%D0%BB%D0%BD%D0%B0%D1%8F%20%D0%B2%D0%B5%D1%80%D1%81%D0%B8%D1%8F-lightgrey?style=flat-square) ![Версия для пациента](https://img.shields.io/badge/%D0%92%D0%B5%D1%80%D1%81%D0%B8%D1%8F%20%D0%B4%D0%BB%D1%8F%20%D0%BF%D0%B0%D1%86%D0%B8%D0%B5%D0%BD%D1%82%D0%B0-lightgrey?style=flat-square) ![Для пожилых](https://img.shields.io/badge/%D0%94%D0%BB%D1%8F%20%D0%BF%D0%BE%D0%B6%D0%B8%D0%BB%D1%8B%D1%85-lightgrey?style=flat-square) ![Карточка](https://img.shields.io/badge/%D0%9A%D0%B0%D1%80%D1%82%D0%BE%D1%87%D0%BA%D0%B0-lightgrey?style=flat-square) ![Сравнение препаратов](https://img.shields.io/badge/%D0%A1%D1%80%D0%B0%D0%B2%D0%BD%D0%B5%D0%BD%D0%B8%D0%B5%20%D0%BF%D1%80%D0%B5%D0%BF%D0%B0%D1%80%D0%B0%D1%82%D0%BE%D0%B2-lightgrey?style=flat-square) ![Проверка фармацевтом](https://img.shields.io/badge/%D0%9F%D1%80%D0%BE%D0%B2%D0%B5%D1%80%D0%BA%D0%B0%20%D1%84%D0%B0%D1%80%D0%BC%D0%B0%D1%86%D0%B5%D0%B2%D1%82%D0%BE%D0%BC-lightgrey?style=flat-square) ![Соответствие](https://img.shields.io/badge/%D0%A1%D0%BE%D0%BE%D1%82%D0%B2%D0%B5%D1%82%D1%81%D1%82%D0%B2%D0%B8%D0%B5-lightgrey?style=flat-square) ![Офлайн](https://img.shields.io/badge/%D0%9E%D1%84%D0%BB%D0%B0%D0%B9%D0%BD-lightgrey?style=flat-square) ![Стандартная библиотека Python](https://img.shields.io/badge/%D0%A1%D1%82%D0%B0%D0%BD%D0%B4%D0%B0%D1%80%D1%82%D0%BD%D0%B0%D1%8F%20%D0%B1%D0%B8%D0%B1%D0%BB%D0%B8%D0%BE%D1%82%D0%B5%D0%BA%D0%B0%20Python-lightgrey?style=flat-square) ![Навык WorkBuddy](https://img.shields.io/badge/%D0%9D%D0%B0%D0%B2%D1%8B%D0%BA%20WorkBuddy-lightgrey?style=flat-square)

---

## Содержание

- [Предыстория](#предыстория)
- [Возможности](#возможности)
- [Структура каталога](#структура-каталога)
- [Установка](#установка)
- [Быстрый старт](#быстрый-старт)
- [Использование скриптов](#использование-скриптов)
- [Соответствие и дисклеймер](#соответствие-и-дисклеймер)
- [История изменений](#история-изменений)
- [Лицензия](#лицензия)

---

## Предыстория

Инструкции к препаратам объёмны, специфичны и оформлены по-разному. Ручное извлечение медленно, неоднородно по детализации и плохо прослеживается; универсальный ИИ может выдумать дозу или пропустить предупреждение.

Этот навык стандартизирует процесс: единый каркас из 12 модулей и поля JSON, явные правила для отсутствующих, дополненных и противоречащих данных, скриптовая проверка структуры и дословное сравнение с оригиналом, обязательная человеческая проверка.

---

## Возможности

- **Каркас из 12 модулей**: один к одному с разделами NMPA, включая предупреждение, клинические испытания, злоупотребление и зависимость, даты одобрения/изменения; поддержка разделов ТКМ.
- **Проверяемый JSON Schema (draft-07)**: все 12 модулей обязательны; отсутствующие поля — `未提及` / `不适用`; « 尚不明确 » из оригинала сохраняется дословно; неоригинальное содержимое требует указания источника.
- **Четыре вида пометок**: `未提及` / `不适用` / `【联网补充】` / `【监管差异】`, связанные с пронумерованными источниками в конце.
- **Скрипт проверки**: структура плюс семантические проверки — идентификаторы источников, согласованность пометок, дословная проверка цифр и текста, напоминание « 尚不明确 » для ТКМ.
- **Рендеринг**: Markdown, HTML (оглавление, печать A4, крупный шрифт), карточка одного препарата, сравнение нескольких препаратов.
- **Шаблон версии для пациента**: упрощённый текст для пожилых с соблюдением отраслевых ограничений.
- **Вымышленный пример**: полный путь исходник → JSON → результат.

---

## Структура каталога

```
drug-label-structurizer/
├── SKILL.md                    # основной файл навыка
├── README*.md                  # шесть языковых версий
├── references/
│   ├── json_schema.md          # описание полей (для человека)
│   └── structured_drug_label.schema.json
├── scripts/
│   ├── label_common.py
│   ├── validate_label.py       # проверка + QA
│   ├── render.py               # JSON → MD / HTML / карточка
│   └── compare.py              # сравнение препаратов
├── assets/
│   ├── label_html_template.html
│   ├── patient_version_template.md
│   └── skill_icon_512.png
└── examples/                   # вымышленный пример
```

---

## Установка

Скопируйте всю папку в каталог пользовательских навыков WorkBuddy:

- Windows: `C:\Users\<имя_пользователя>\.workbuddy\skills\drug-label-structurizer\`
- macOS / Linux: `~/.workbuddy/skills/drug-label-structurizer/`

Скриптам нужен Python 3.8+ (только стандартная библиотека); `jsonschema` используется автоматически, если установлен.

---

## Быстрый старт

Прикрепите инструкцию в WorkBuddy и укажите нужный результат, например:

- « Структурируй инструкцию и выдай Markdown и JSON »
- « Сделай версию для пациента (крупный шрифт) »
- « Сравни инструкции A и B в таблице »

По умолчанию используется только предоставленная инструкция, поиск в сети не проводится; при необходимости ИИ спрашивает разрешение. После проверки и перед созданием отчёта ИИ перечисляет все возможные версии для выбора.

---

## Использование скриптов

```bash
python scripts/validate_label.py label.json --source label_source.txt --report label_qa.md
python scripts/render.py label.json --format md
python scripts/render.py label.json --format html          # --large — крупный шрифт
python scripts/render.py label.json --format card
python scripts/compare.py a.json b.json -o compare.md
python scripts/validate_label.py examples/demo_label.json --source examples/demo_source.txt
```

Коды возврата `validate_label.py`: 0 — ошибок нет, 1 — есть ошибки, 2 — проблема с аргументами.

---

## Соответствие и дисклеймер

- Навык только структурирует информацию, **не является медицинской рекомендацией** и не заменяет решение врача или фармацевта.
- Результаты ИИ можно использовать только после проверки квалифицированным специалистом.
- Результаты нельзя использовать для рекламы и продвижения лекарств; версия для пациента по рецепту предназначена только для использования в медицинском учреждении; таблицы сравнения лишь сопоставляют текст оригинала без оценки преимуществ.
- Личные данные пациентов не загружаются и не сохраняются.
- Все названия препаратов, компании и номера регистрации в примерах вымышлены.

---

## История изменений

### 0.2.2 (2026-11-25)
- В карточку добавлен раздел «Реестр исправлений оригинала»; номер версии и история заполнены.
- Добавлены версия для пациента и версия с крупным шрифтом (19pt, печать 16pt); дозировки, противопоказания и серьёзные побочные эффекты скопированы дословно.
- Добавлена иконка 512×512, созданная только стандартной библиотекой, без зависимости от шрифтов.

### 0.2.1 (2026-11-25)
- Краткая версия стала основой по умолчанию; пункты и таблицы проверяются по сегментам и ячейкам против оригинала.
- Предупреждение оформлено как оригинальная рамка; таблицы частоты побочных эффектов и дифференциальной диагностики нефротоксичности/отторжения включены дословно.
- Добавлен механизм исправлений (`meta.corrections`); исправление только после подтверждения пользователем.
- Перед отчётом перечисляются все возможные версии для выбора.

### 0.2.0 (2026-11-24)
- Схема переписана: 12 обязательных модулей, происхождение каждого поля, универсальная структура `items`; названия разделов приведены к NMPA.
- Добавлены скрипты проверки/рендеринга/сравнения, шаблон для пациента и вымышленный пример.
- HTML-шаблон: сначала свободные шрифты, печать A4, крупный шрифт, исправления по соответствию.

### 0.1.0
- Первая версия.

---

## Лицензия

MIT License.
