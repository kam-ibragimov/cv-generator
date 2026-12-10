# CV Generator

[English](#english) | [Русский](#русский)

## English

A command-line program that builds a CV from a YAML file. It produces PDF and
Markdown.

### Origin

This is a modified copy of [RenderCV](https://github.com/rendercv/rendercv) version 2.8.
The original was created by Sina Atalay and the project's contributors.

- Original source code: https://github.com/rendercv/rendercv
- Original documentation: https://docs.rendercv.com

This repository is developed separately and is not an official version of RenderCV. The
package and the command are still named `rendercv`, as in the original.

Differences from the original:

- only English and Russian are built in;
- HTML and PNG output is removed;
- `build.bat` and `build.sh` build all CVs in one run;
- packages are installed with `pip` instead of `uv`;
- the check for new RenderCV versions is removed;
- the documentation site, Docker files, and release tooling are removed.

### How it works

```
YAML → data validation → templates → Typst → PDF
                                 └→ Markdown
```

1. The program reads the YAML file and validates it. If the data contains an error, it
   shows exactly where.
2. The data is inserted into Jinja2 templates according to the selected theme and
   language.
3. The templates produce a [Typst](https://typst.app) document and a Markdown file.
4. Typst creates the PDF.

### Installation

You need Python 3.12 or newer. Download the project with [Git](https://git-scm.com) or as a
ZIP archive from GitHub:

```bash
git clone https://github.com/kam-ibragimov/cv-generator.git
```

Nothing else has to be installed by hand: the first build creates a virtual environment in
`.venv` and installs the packages from `requirements.txt` into it. This requires an internet
connection and about 200 MB of disk space.

### Usage

1. Copy a YAML file from the [examples](examples) folder to `my_cv` and edit it. There can
   be several files, for example `cv_en.yaml` and `cv_ru.yaml`.
2. Run the build:
   - Windows: double-click `build.bat`;
   - Linux: run `sh build.sh`.
3. Find the PDF and Markdown files in `my_cv/output`, in a separate folder for each YAML
   file. The `.typ` file next to them is the source of the PDF.

Files in `my_cv` are ignored by Git, so personal data does not end up in the repository.
Keep your own backup of them.

For a CV in Russian, start from `examples/Ivan_Ivanov_RU_CV.yaml`: it already has suitable
settings. In other files, set the language for Russian labels and dates:

```yaml
locale:
  language: russian
```

The original commands are also available. Skip the first and third lines if you have
already run the build:

```bash
python -m venv .venv
.venv\Scripts\activate           # Linux: source .venv/bin/activate
pip install -r requirements.txt
rendercv new "John Doe"
rendercv render John_Doe_CV.yaml
```

With the `--watch` option, `render` rebuilds the CV every time the file is saved.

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

### Choosing a theme

The theme is set in the `design` block of the YAML file:

```yaml
design:
  theme: classic
```

Replace `classic` with another name from the table, save the file, and run the build again.

| Theme | Look | Sample |
|---|---|---|
| `classic` | Blue headings with a line | [PDF](examples/John_Doe_ClassicTheme_CV.pdf) |
| `engineeringclassic` | Thin blue headings with a line | [PDF](examples/John_Doe_EngineeringclassicTheme_CV.pdf) |
| `ember` | Red centered headings | [PDF](examples/John_Doe_EmberTheme_CV.pdf) |
| `ink` | Purple headings, compact text | [PDF](examples/John_Doe_InkTheme_CV.pdf) |
| `harvard` | Black and white, centered headings | [PDF](examples/John_Doe_HarvardTheme_CV.pdf) |
| `engineeringresumes` | Black and white, headings with a line | [PDF](examples/John_Doe_EngineeringresumesTheme_CV.pdf) |
| `sb2nov` | Black and white, with italics | [PDF](examples/John_Doe_Sb2novTheme_CV.pdf) |
| `moderncv` | Blue bars and dates on the left | [PDF](examples/John_Doe_ModerncvTheme_CV.pdf) |
| `opal` | Green centered headings | [PDF](examples/John_Doe_OpalTheme_CV.pdf) |

The `moderncv` and `opal` fonts have no Cyrillic letters, so these themes do not suit CVs in
Russian.

To compare themes, put several copies of your file in `my_cv`, for example `cv_classic.yaml`
and `cv_ink.yaml`, and set a different theme in each. One run builds them all.

### Tests

```bash
pip install -r requirements-dev.txt
pytest
```

### License

The project is distributed under the MIT License, like the original. Copyright in the
original RenderCV code belongs to its authors, see [LICENSE](LICENSE).

The repository also includes the
[typst-fontawesome](https://github.com/duskmoon314/typst-fontawesome) 0.6.0 package by
duskmoon314 (Campbell He), [MIT License](src/rendercv/renderer/typst_fontawesome/LICENSE).

---

## Русский

Консольная программа, которая собирает резюме из YAML-файла. На выходе получаются PDF
и Markdown.

### Происхождение

Это модифицируемая копия проекта [RenderCV](https://github.com/rendercv/rendercv)
версии 2.8. Автор оригинала — Sina Atalay и участники проекта.

- Исходный код оригинала: https://github.com/rendercv/rendercv
- Документация оригинала: https://docs.rendercv.com

Этот репозиторий развивается отдельно и не является официальной версией RenderCV.
Пакет и команда пока называются `rendercv`, как в оригинале.

Отличия от оригинала:

- встроены только английский и русский языки;
- убрано создание HTML и PNG;
- `build.bat` и `build.sh` собирают все резюме за один запуск;
- пакеты ставятся через `pip`, а не через `uv`;
- убрана проверка новых версий RenderCV;
- удалены сайт документации, файлы Docker и инструменты выпуска версий.

### Как это работает

```
YAML → проверка данных → шаблоны → Typst → PDF
                               └→ Markdown
```

1. Программа читает YAML-файл и проверяет его. Если в данных есть ошибка, она
   показывает, где именно.
2. Данные подставляются в шаблоны Jinja2 с учётом выбранной темы и языка.
3. Из шаблонов получаются документ [Typst](https://typst.app) и файл Markdown.
4. Typst создаёт PDF.

### Установка

Нужен Python 3.12 или новее. Скачайте проект через [Git](https://git-scm.com) или
ZIP-архивом с GitHub:

```bash
git clone https://github.com/kam-ibragimov/cv-generator.git
```

Больше ничего ставить вручную не нужно: при первой сборке создаётся виртуальное окружение
`.venv`, и в него устанавливаются пакеты из `requirements.txt`. Для этого нужны интернет и
около 200 МБ на диске.

### Использование

1. Скопируйте YAML-файл из папки [examples](examples) в `my_cv` и отредактируйте его.
   Файлов может быть несколько, например `cv_en.yaml` и `cv_ru.yaml`.
2. Запустите сборку:
   - Windows: двойной щелчок по `build.bat`;
   - Linux: команда `sh build.sh`.
3. Готовые PDF и Markdown появятся в `my_cv/output`, для каждого YAML-файла в своей папке.
   Файл `.typ` рядом с ними — исходник PDF.

Файлы из `my_cv` не попадают в Git, поэтому личные данные не окажутся в репозитории.
Резервную копию храните отдельно.

Для резюме на русском возьмите `examples/Ivan_Ivanov_RU_CV.yaml`: в нём уже есть
подходящие настройки. В других файлах для русских подписей и дат укажите язык:

```yaml
locale:
  language: russian
```

Команды оригинала тоже работают. Если сборка уже запускалась, первую и третью строки
пропустите:

```bash
python -m venv .venv
.venv\Scripts\activate           # Linux: source .venv/bin/activate
pip install -r requirements.txt
rendercv new "John Doe"
rendercv render John_Doe_CV.yaml
```

С параметром `--watch` команда `render` пересобирает резюме при каждом сохранении файла.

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

### Выбор темы

Тема оформления задаётся в блоке `design` YAML-файла:

```yaml
design:
  theme: classic
```

Замените `classic` на другое название из таблицы, сохраните файл и снова запустите сборку.

| Тема | Как выглядит | Образец |
|---|---|---|
| `classic` | Синие заголовки с линией | [PDF](examples/John_Doe_ClassicTheme_CV.pdf) |
| `engineeringclassic` | Тонкие синие заголовки с линией | [PDF](examples/John_Doe_EngineeringclassicTheme_CV.pdf) |
| `ember` | Красные заголовки по центру | [PDF](examples/John_Doe_EmberTheme_CV.pdf) |
| `ink` | Фиолетовые заголовки, плотный текст | [PDF](examples/John_Doe_InkTheme_CV.pdf) |
| `harvard` | Чёрно-белая, заголовки по центру | [PDF](examples/John_Doe_HarvardTheme_CV.pdf) |
| `engineeringresumes` | Чёрно-белая, заголовки с линией | [PDF](examples/John_Doe_EngineeringresumesTheme_CV.pdf) |
| `sb2nov` | Чёрно-белая, с курсивом | [PDF](examples/John_Doe_Sb2novTheme_CV.pdf) |
| `moderncv` | Синие полосы и даты слева | [PDF](examples/John_Doe_ModerncvTheme_CV.pdf) |
| `opal` | Зелёные заголовки по центру | [PDF](examples/John_Doe_OpalTheme_CV.pdf) |

В шрифтах тем `moderncv` и `opal` нет кириллицы, поэтому для резюме на русском они не
подходят.

Чтобы сравнить темы, положите в `my_cv` несколько копий своего файла, например
`cv_classic.yaml` и `cv_ink.yaml`, и укажите в каждой свою тему. Все они соберутся за один
запуск.

### Тесты

```bash
pip install -r requirements-dev.txt
pytest
```

### Лицензия

Проект распространяется по лицензии MIT, как и оригинал. Авторские права на исходный код
RenderCV принадлежат его авторам, см. [LICENSE](LICENSE).

В репозиторий также включён пакет
[typst-fontawesome](https://github.com/duskmoon314/typst-fontawesome) 0.6.0, автор —
duskmoon314 (Campbell He), [лицензия MIT](src/rendercv/renderer/typst_fontawesome/LICENSE).
