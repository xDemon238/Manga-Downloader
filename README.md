# Manga Downloader

A desktop app for downloading manga chapters and volumes from MangaLib through its API.

## Features

- Paste a MangaLib link: the app finds the title, volume, chapter and translation branch.
- Batch download of several chapters and volumes in one run, with a range generator for quick input.
- Downloads run in a background thread, so the window never freezes.
- Live log of downloaded pages and errors.
- Ctrl+A, C, V, X, Z and Y work in every field with any keyboard layout.

## Tech stack

- Python 3.10+
- Tkinter: interface
- requests: API and image downloads
- Pillow: images in the interface

## Project structure

```text
Manga-Downloader/
├── main.py
├── modules/
│   ├── download.py      Downloads the pages of a chapter
│   ├── get_api.py       Turns a MangaLib link into API parameters
│   └── gui.py           Window, input fields and log
├── source/              Logos
└── requirements.txt
```

## How it was made

I wrote it myself. AI only helped with small things.
