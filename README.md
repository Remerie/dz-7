# Лабораторная работа 7. Основы тестирования кода на Python

Цель: написать автоматические тесты с unittest и pytest, применить параметризацию, фикстуру, mock и TDD, измерить покрытие кода.

Условие: [dz-7.md](https://github.com/Kulikova-A18/python-iu8-13M-2026-2027/blob/main/dz-7.md).

## Запуск

Выполнить из корневой папки проекта. Для Windows:

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m unittest discover -s tests -p test_unittest.py -v
.\.venv\Scripts\python.exe -m pytest -v
.\.venv\Scripts\python.exe -m pytest --cov=text_utils --cov-report=term-missing --cov-fail-under=90
```

В Linux вместо `py` используется `python3`, а путь к интерпретатору в виртуальном окружении — `.venv/bin/python`.

## Выполнение

- Пять тестов is_palindrome на unittest и пять параметризованных случаев на pytest.
- Проверка word_count, включая TypeError при передаче числа.
- Фикстура sample_text используется в двух тестах.
- Время для greeting и HTTP-ответы для get_quote подменяются через unittest.mock.patch.
- Функция capitalize_words разработана методом TDD. Слова выделяются по пробельным символам, первая буква переводится в верхний регистр, остальные — в нижний; между словами остаётся один пробел.

## Результат

Проверено на Python 3.12.16: unittest — 5 тестов; pytest — 25 успешных случаев (включая эти 5 unittest-тестов). Покрытие строк модуля text_utils.py — 100% при требовании не менее 90%.

Отчёт запуска: `coverage.txt`. История коммитов и результаты этапов TDD: `TDD.md`.

Реальные HTTP-запросы при выполнении тестов не отправляются.
