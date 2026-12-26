# Лабораторная работа № 7. Основы тестирования кода на Python

## 1. Цель работы

Освоить модульное тестирование с помощью `unittest` и `pytest`, параметризацию, фикстуры, подмену зависимостей, разработку методом TDD и измерение покрытия исходного кода тестами.


## 2. Ход выполнения

Для тестирования использован предоставленный модуль `text_utils.py`. Исходные функции `is_palindrome`, `word_count`, `greeting` и `get_quote` сохранены без изменений. Дополнительно реализована функция `capitalize_words`.

Среда выполнения: Python 3.12.16, pytest 9.2.0, pytest-cov 7.1.0, ОС Linux.

| Инструмент / объект | Проверенные сценарии | Количество |
|---|---|---:|
| unittest / `is_palindrome` | Палиндром, пробелы и пунктуация, отрицательный случай, пустая строка, разный регистр | 5 |
| pytest / `is_palindrome` | Те же сценарии с использованием `@pytest.mark.parametrize` | 5 |
| pytest / `word_count` | Повторы, регистр, пунктуация, пустая строка, исключение `TypeError` при передаче числа | 5 |
| Фикстура `sample_text` | Длинный текст из `conftest.py` используется в тестах подсчёта слов и проверки палиндрома | 2 |
| Mock / `greeting` | Подмена текущего времени: утро, день, вечер | 3 |
| Mock / `get_quote` | Успешный HTTP-ответ и исключение `HTTPError` при вызове `raise_for_status()` | 2 |
| TDD / `capitalize_words` | Обычная строка, смешанный регистр, пустая строка | 3 |
| **Итого** | **Все тестовые случаи** | **25** |

Для подмены времени и HTTP-ответов используется `unittest.mock.patch`. Тесты не зависят от времени выполнения и доступности внешнего HTTP-сервера.

## 3. Результаты тестирования

### 3.1. unittest

```bash
python -m unittest discover -s tests -p test_unittest.py -v
```

Все пять тестов функции `is_palindrome` пройдены успешно.

<img width="1250" height="442" alt="image" src="https://github.com/user-attachments/assets/baa261ca-d810-4fb7-bea4-5c5377a1334e" />


### 3.2. pytest

```bash
python -m pytest -q tests/test_pytest.py
```

Все 20 тестовых случаев из файла `test_pytest.py` пройдены успешно.

<img width="1250" height="200" alt="image" src="https://github.com/user-attachments/assets/ecc317d1-47b9-4cab-836b-b9d74176c83e" />


### 3.3. Покрытие кода

```bash
python -m pytest -q --cov=text_utils --cov-report=term-missing --cov-fail-under=90
```

<img width="1250" height="443" alt="image" src="https://github.com/user-attachments/assets/20100f15-4235-4e25-b0bb-0714009327b2" />


| Показатель | Результат |
|---|---:|
| Всего тестовых случаев | 25 |
| Успешно пройдено | 25 |
| Ошибок | 0 |
| Исполняемых строк | 27 |
| Непокрытых строк | 0 |
| Требуемое покрытие | 90% |
| Фактическое покрытие | **100%** |

При общем запуске pytest учитываются в том числе пять тестов unittest. Полный текстовый отчёт сохранён в файле `coverage.txt` исходного проекта.

Покрытие 100% означает, что все исполняемые строки модуля были задействованы, но не гарантирует отсутствия всех возможных ошибок.

## 4. Реализация функции методом TDD

Для проверки этапов использованы отдельные состояния проекта из сохранённых Git-коммитов. Выполнены повторные запуски трёх параметризованных тестовых случаев функции `capitalize_words`.

### Red — написание тестов

Коммит: `b71018f`.

На первом этапе добавлены тесты для функции `capitalize_words`, которая ещё не была реализована.

```bash
python -m pytest -q -k capitalize_words --tb=line
```

В результате получено ожидаемое исключение `AttributeError`: функция отсутствует. Три теста не пройдены.

<img width="1250" height="601" alt="image" src="https://github.com/user-attachments/assets/e2fa59bd-213f-4ec5-934f-dcd25fbc6979" />


### Green — реализация функции

Коммит: `d0d39c0`.

Добавлена минимальная реализация: цикл по словам с вызовом метода `capitalize()`.

```python
def capitalize_words(text: str) -> str:
    result = []
    for word in text.split():
        result.append(word.capitalize())
    return " ".join(result)
```

```bash
python -m pytest -q -k capitalize_words
```

Все три теста пройдены.

<img width="1250" height="200" alt="image" src="https://github.com/user-attachments/assets/44ab34dd-7e42-4322-b099-99c76301cd7d" />


### Refactor — рефакторинг

Коммит: `d933e71`.

Цикл заменён генераторным выражением без изменения поведения функции.

```python
def capitalize_words(text: str) -> str:
    return " ".join(word.capitalize() for word in text.split())
```

После повторного запуска все три теста пройдены.

<img width="1250" height="200" alt="image" src="https://github.com/user-attachments/assets/8ee2acd3-cbe2-444c-aa04-6fec35cc6e14" />


Скриншоты получены из окна просмотра фактического консольного вывода повторных запусков тестов.

## 5. Вывод

В ходе лабораторной работы реализованы модульные тесты, применены параметризация, фикстуры и подмена зависимостей. Новая функция разработана методом TDD с соблюдением последовательности Red, Green и Refactor.

Все 25 тестовых случаев успешно пройдены. Покрытие строк модуля `text_utils.py` составляет 100%, что превышает требование задания в 90%.
