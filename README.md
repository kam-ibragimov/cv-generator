# CV Generator

[English](#english) | [Русский](#русский)

## English

A command-line program that builds a CV from a YAML file. It produces PDF, PNG, Markdown,
and HTML.

### Origin

This is a modified copy of [RenderCV](https://github.com/rendercv/rendercv) version 2.8.
The original was created by Sina Atalay and the project's contributors.

- Original source code: https://github.com/rendercv/rendercv
- Original documentation: https://docs.rendercv.com

This repository is developed separately and is not an official version of RenderCV. The
package and the command are still named `rendercv`, as in the original.

### How it works

```
YAML → data validation → templates → Typst → PDF and PNG
                                 └→ Markdown → HTML
```

1. The program reads the YAML file and validates it. If the data contains an error, it
   shows exactly where.
2. The data is inserted into Jinja2 templates according to the selected theme and
   language.
3. The templates produce a [Typst](https://typst.app) document and a Markdown file.
4. Typst creates the PDF and PNG files, and the Markdown is converted to HTML.

### Installation

You need [Git](https://git-scm.com), [uv](https://docs.astral.sh/uv/), and Python 3.12 or
newer.

```bash
git clone https://github.com/kam-ibragimov/cv-generator.git
cd cv-generator
uv sync --frozen --all-extras
```

### Usage

Create a file with a sample CV:

```bash
uv run --frozen --all-extras rendercv new "John Doe"
```

Add `--locale russian` for Russian labels and dates, or choose another theme with, for
example, `--theme harvard`.

Edit `John_Doe_CV.yaml` and build the CV:

```bash
uv run --frozen --all-extras rendercv render John_Doe_CV.yaml
```

The result appears in the `rendercv_output` folder. With the `--watch` option, the CV is
rebuilt every time the file is saved.

### Input file

| Block | What it describes |
|---|---|
| `cv` | Content: name, contacts, sections |
| `design` | Theme, colors, fonts, margins |
| `locale` | Language of labels and month names |
| `settings` | Build options |

A short example:

```yaml
cv:
  name: John Doe
  location: San Francisco, CA
  email: john.doe@email.com
  sections:
    education:
      - institution: Princeton University
        area: Computer Science
        degree: PhD
        start_date: 2018-09
        end_date: 2023-05
    skills:
      - label: Languages
        details: Python, C++, SQL
design:
  theme: classic
locale:
  language: english
```

Built-in themes: `classic`, `ember`, `engineeringclassic`, `engineeringresumes`,
`harvard`, `ink`, `moderncv`, `opal`, `sb2nov`. Sample YAML and PDF files for each theme
are in the [examples](examples) folder.

### Tests

```bash
uv run --frozen --all-extras pytest
```

### License

The project is distributed under the MIT License, like the original. Copyright in the
original RenderCV code belongs to its authors, see [LICENSE](LICENSE).

The repository also includes the
[typst-fontawesome](https://github.com/duskmoon314/typst-fontawesome) 0.6.0 package by
duskmoon314 (Campbell He), [MIT License](src/rendercv/renderer/typst_fontawesome/LICENSE).

---

## Русский

Консольная программа, которая собирает резюме из YAML-файла. На выходе получаются PDF,
PNG, Markdown и HTML.

### Происхождение

Это модифицируемая копия проекта [RenderCV](https://github.com/rendercv/rendercv)
версии 2.8. Автор оригинала — Sina Atalay и участники проекта.

- Исходный код оригинала: https://github.com/rendercv/rendercv
- Документация оригинала: https://docs.rendercv.com

Этот репозиторий развивается отдельно и не является официальной версией RenderCV.
Пакет и команда пока называются `rendercv`, как в оригинале.

### Как это работает

```
YAML → проверка данных → шаблоны → Typst → PDF и PNG
                               └→ Markdown → HTML
```

1. Программа читает YAML-файл и проверяет его. Если в данных есть ошибка, она
   показывает, где именно.
2. Данные подставляются в шаблоны Jinja2 с учётом выбранной темы и языка.
3. Из шаблонов получаются документ [Typst](https://typst.app) и файл Markdown.
4. Typst создаёт PDF и PNG, а Markdown преобразуется в HTML.

### Установка

Нужны [Git](https://git-scm.com), [uv](https://docs.astral.sh/uv/) и Python 3.12 или
новее.

```bash
git clone https://github.com/kam-ibragimov/cv-generator.git
cd cv-generator
uv sync --frozen --all-extras
```

### Использование

Создать файл с примером резюме:

```bash
uv run --frozen --all-extras rendercv new "John Doe"
```

Для русских подписей и дат добавьте `--locale russian`, для другой темы — например,
`--theme harvard`.

Отредактировать `John_Doe_CV.yaml` и собрать резюме:

```bash
uv run --frozen --all-extras rendercv render John_Doe_CV.yaml
```

Результат появится в папке `rendercv_output`. С параметром `--watch` резюме будет
пересобираться при каждом сохранении файла.

### Входной файл

| Блок | Что описывает |
|---|---|
| `cv` | Содержание: имя, контакты, разделы |
| `design` | Тема, цвета, шрифты, отступы |
| `locale` | Язык подписей и названий месяцев |
| `settings` | Параметры сборки |

Короткий пример:

```yaml
cv:
  name: John Doe
  location: San Francisco, CA
  email: john.doe@email.com
  sections:
    education:
      - institution: Princeton University
        area: Computer Science
        degree: PhD
        start_date: 2018-09
        end_date: 2023-05
    skills:
      - label: Languages
        details: Python, C++, SQL
design:
  theme: classic
locale:
  language: english
```

Встроенные темы: `classic`, `ember`, `engineeringclassic`, `engineeringresumes`,
`harvard`, `ink`, `moderncv`, `opal`, `sb2nov`. Примеры YAML и PDF для каждой лежат в
папке [examples](examples).

### Тесты

```bash
uv run --frozen --all-extras pytest
```

### Лицензия

Проект распространяется по лицензии MIT, как и оригинал. Авторские права на исходный код
RenderCV принадлежат его авторам, см. [LICENSE](LICENSE).

В репозиторий также включён пакет
[typst-fontawesome](https://github.com/duskmoon314/typst-fontawesome) 0.6.0, автор —
duskmoon314 (Campbell He), [лицензия MIT](src/rendercv/renderer/typst_fontawesome/LICENSE).
