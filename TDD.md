# Разработка capitalize_words методом TDD

## История коммитов

Команда: `git log --reverse --oneline`.

```text
ae6c7a0 Initial: исходный модуль и тесты
b71018f Red: тесты для capitalize_words
d0d39c0 Green: реализация capitalize_words
d933e71 Refactor: упрощение capitalize_words
```

На каждом этапе выполнялась команда:

```bash
python -m pytest -q -k capitalize_words
```

## Red

Добавлены три параметризованных тестовых случая для обычной строки, смешанного регистра и пустой строки. Функция ещё отсутствовала.

Фрагмент фактического вывода:

```text
E       AttributeError: module 'text_utils' has no attribute 'capitalize_words'
3 failed, 22 deselected in 0.11s
```

## Green

Добавлена минимальная реализация:

```python
def capitalize_words(text: str) -> str:
    result = []
    for word in text.split():
        result.append(word.capitalize())
    return " ".join(result)
```

Результат запуска:

```text
...                                                                      [100%]
3 passed, 22 deselected in 0.11s
```

## Refactor

Цикл заменён генераторным выражением без изменения поведения функции:

```python
def capitalize_words(text: str) -> str:
    return " ".join(word.capitalize() for word in text.split())
```

Результат запуска:

```text
...                                                                      [100%]
3 passed, 22 deselected in 0.08s
```

После рефакторинга весь набор из 25 тестовых случаев успешно выполнен; покрытие составляет 100%. Полный вывод pytest-cov находится в coverage.txt.
