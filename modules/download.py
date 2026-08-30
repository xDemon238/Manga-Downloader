from tkinter import END

import requests
import os


def download(API_URL, params, manga_name, logs_entry, errors):
    save_dir = f"-Manga-/{manga_name}/Том {params['volume']} Глава {params['number']}"
    os.makedirs(save_dir, exist_ok=True)

    headers = {
        "Referer": "https://mangalib.me/",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }

    response = requests.get(API_URL, params=params, headers=headers)
    response.raise_for_status()

    data = response.json()

    pages = data["data"]["pages"]

    BASE_IMG_URL = "https://img33.imgslib.link/"

    for i, page in enumerate(pages, 1):
        partial_url = page.get("url")
        if partial_url:
            if partial_url.startswith("//"):
                partial_url = partial_url[2:]

            img_url = BASE_IMG_URL + partial_url
            filename = os.path.join(save_dir, f"{i:03}.jpg")
            logs_entry.insert(END, f"{img_url}\n")
            logs_entry.see(END)

            img_resp = requests.get(img_url, headers=headers)
            if img_resp.status_code == 200:
                with open(filename, "wb") as f:
                    f.write(img_resp.content)
                logs_entry.insert(END, f"Сохранено: {filename}\n")
                logs_entry.see(END)
            else:
                errors.append(f"Ошибка скачивания {img_url} — статус {img_resp.status_code}\n")
                logs_entry.insert(END, f"❌ Ошибка скачивания {img_url} — статус {img_resp.status_code}\n")
                logs_entry.see(END)
        else:
            errors.append(f"❌ Нет ссылки на картинку в странице {i}\n")
            logs_entry.insert(END, f"❌ Нет ссылки на картинку в странице {i}\n")
            logs_entry.see(END)
