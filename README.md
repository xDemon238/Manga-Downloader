# Manga Downloader

Десктопное приложение с графическим интерфейсом для автоматизированного скачивания глав и томов манги с платформы MangaLib через API.

## Features

* Парсинг ссылок MangaLib и автоопределение идентификаторов манги, томов и глав.
* Пакетная загрузка нескольких глав и томов за один запуск.
* Встроенный генератор диапазонов томов и глав для быстрого заполнения.
* Многопоточная загрузка (GUI не зависает во время скачивания).
* Логирование процесса загрузки и ошибок в реальном времени.
* Поддержка горячих клавиш (Ctrl+A, Ctrl+C, Ctrl+V, Ctrl+X, Ctrl+Z, Ctrl+Y) для всех полей ввода.

## Tech Stack

* Python 3.10+
* Tkinter (встроенная библиотека GUI)
* requests 2.31.0+
* Pillow 10.0.0+

## Installation & Usage

1. Клонируйте репозиторий:
   `git clone https://github.com/xDemon238/Manga-Downloader.git`

2. Перейдите в директорию проекта:
   `cd manga-downloader`

3. Установите зависимости:
   `pip install -r requirements.txt`

4. Запустите приложение:
   `python main.py`

## Project Structure

```text
manga-downloader/
├── modules/
│   ├── download.py
│   ├── get_api.py
│   └── gui.py
├── source/
│   ├── manga_logo.png
│   └── serpentia_logo.png
├── main.py
├── requirements.txt
└── .gitignore