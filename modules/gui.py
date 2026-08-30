import os
import re
import sys
from tkinter import *
from PIL import Image, ImageTk
from modules.get_api import get_api
import threading
from modules.download import download as download_manga


def resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)
    return os.path.join(os.path.abspath("."), relative_path)


def load_img(path, size):
    full_path = resource_path(path)
    img = Image.open(full_path)
    img = img.resize(size, Image.Resampling.LANCZOS)
    return ImageTk.PhotoImage(img)


def create_child(root, entry):
    def fill(value, entry):
        tom_value = value[0].get()
        chapter1_value = value[1].get()
        chapter2_value = value[2].get()
        if tom_value.isdigit() and chapter1_value.isdigit() and chapter2_value.isdigit():
            tom_value, chapter1_value, chapter2_value = int(tom_value), int(chapter1_value), int(chapter2_value)
            for i in range(chapter1_value, chapter2_value + 1):
                entry.insert(INSERT, f'{tom_value} - {i}\n', 'center')

    WIDTH = 309
    HEIGHT = 162

    child = Toplevel(root)
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = (screen_width // 2) - (WIDTH // 2)
    y = (screen_height // 2) - (HEIGHT // 2)
    child.resizable(False, False)
    child.geometry(f'{WIDTH}x{HEIGHT}+{x}+{y}')
    child.title('// serpentia.dev //')
    child.config(bg="#0A0A0A")
    child_canvas = Canvas(child, bg="#0A0A0A", highlightthickness=0, width=WIDTH, height=HEIGHT)
    child_canvas.pack()

    tom_label = Label(child, bg='#0a0a0a', font=('Arial', 14), fg='#fff', text='Том')
    tom_entry = Entry(child, bg='#212121', font=('Arial', 14), fg='#fff', justify='center', insertbackground='#cc7d09',
                      selectbackground='#a15b00')

    chapter1_label = Label(child, bg='#0a0a0a', font=('Arial', 14), fg='#fff', text='ОТ | Глава | ДО')
    chapter1_entry = Entry(child, bg='#212121', font=('Arial', 14), fg='#fff', justify='center',
                           insertbackground='#cc7d09',
                           selectbackground='#a15b00')

    chapter2_entry = Entry(child, bg='#212121', font=('Arial', 14), fg='#fff', justify='center',
                           insertbackground='#cc7d09',
                           selectbackground='#a15b00')

    fill_button = Button(child, bg='#252527', font=('Arial', 14), fg='#fff', text='заполнить',
                         command=lambda: fill((tom_entry, chapter1_entry, chapter2_entry), entry))

    child_canvas.create_window(19, 13, width=61, height=22, anchor='nw', window=tom_label)
    child_canvas.create_window(19, 40, width=61, height=61, anchor='nw', window=tom_entry)
    child_canvas.create_window(144, 13, width=149, height=22, anchor='nw', window=chapter1_label)
    child_canvas.create_window(144, 40, width=61, height=61, anchor='nw', window=chapter1_entry)
    child_canvas.create_window(228, 40, width=61, height=61, anchor='nw', window=chapter2_entry)
    child_canvas.create_window(13, 114, width=283, height=35, anchor='nw', window=fill_button)

    child.focus_set()


def create_root(on_link_paste=None):
    def handle_download(link_entry, manga_name_entry, tom_number_text, button):
        def download_worker():
            errors = []
            try:
                link_text = link_entry.get()
                if not link_text:
                    logs_entry.insert(END, "Ссылка не указана.\n")
                    logs_entry.see(END)
                    return

                api_result = get_api(link_text)
                if 'error' in api_result:
                    logs_entry.insert(END, f"{api_result['error']}\n")
                    logs_entry.see(END)
                    return

                manga_title = manga_name_entry.get().strip()
                if not manga_title:
                    if api_result.get('manga_name'):
                        manga_title = api_result['manga_name']
                    else:
                        logs_entry.insert(END, "Название манги не указано.\n")
                        logs_entry.see(END)
                        return
                manga_title = re.sub(r'[\\/:\*\?"<>\|]', '', manga_title)

                chapters = tom_number_text.get("1.0", END).strip().splitlines()

                for chapter in chapters:
                    if " - " not in chapter:
                        errors.append(f'Ошибка: {chapter}')
                        continue

                    volume, number = chapter.split(" - ")
                    number = number.replace(',', '.')

                    if '.' in number:
                        number = float(number.strip())
                    else:
                        number = int(number.strip())

                    params = {}
                    bh_id = next(
                        (p['branch_id'] for p in api_result['params'] if isinstance(p, dict) and 'branch_id' in p),
                        None)

                    if bh_id:
                        params['branch_id'] = bh_id
                    if 'volume' in api_result['params']:
                        params['volume'] = volume
                    if 'number' in api_result['params']:
                        params['number'] = number

                    logs_entry.insert(END, f"\t\tСкачиваю: Том {params['volume']} Глава {params['number']}\n")
                    logs_entry.see(END)
                    try:
                        download_manga(api_result["API_URL"], params, manga_title, logs_entry, errors)
                        logs_entry.insert(END, f"\t\tГотово: Том {params['volume']} Глава {params['number']}\n\n\n\n")
                        tom_number_text.delete("1.0", "2.0")
                    except Exception as e:
                        error_msg = f"Ошибка при скачивании: Том {params.get('volume')} Глава {params.get('number')} — {e}"
                        errors.append(error_msg)
                        logs_entry.insert(END, error_msg + "\n")
                        tom_number_text.delete("1.0", "2.0")
                    finally:
                        logs_entry.see(END)


            except Exception as e:
                logs_entry.insert(END, f"Ошибка: {e}\n")
                logs_entry.see(END)
            finally:
                logs_entry.insert(END, f"\n\n\n\n\t\tГотово!\n")
                if errors:
                    for i in errors:
                        logs_entry.insert(END, f"{i}\n")
                        logs_entry.see(END)
                button.config(state='normal')
                logs_entry.see(END)

        button.config(state='disabled')
        threading.Thread(target=download_worker, daemon=True).start()

    def on_enter(event):
        result = get_api(link.get())
        if on_link_paste:
            on_link_paste(result)

    def handle_ctrl(event):
        widget = event.widget
        if (event.state & 0x4) != 0:  # Ctrl зажат
            keycode = event.keycode

            if keycode == 65:  # Ctrl+A
                if isinstance(widget, Text):
                    widget.tag_add('sel', '1.0', 'end')
                elif isinstance(widget, Entry):
                    widget.select_range(0, 'end')
                return "break"

            elif keycode == 67:  # Ctrl+C
                try:
                    if isinstance(widget, Text):
                        text = widget.get("sel.first", "sel.last")
                    elif isinstance(widget, Entry):
                        text = widget.selection_get()
                    else:
                        text = ''
                    widget.clipboard_clear()
                    widget.clipboard_append(text)
                except Exception:
                    pass
                return "break"


            elif keycode == 86:  # Ctrl+V
                try:
                    text_to_insert = widget.clipboard_get()
                    if isinstance(widget, Text):
                        try:
                            widget.delete(widget.index("sel.first"), widget.index("sel.last"))
                        except:
                            pass
                        widget.insert(INSERT, text_to_insert)
                    elif isinstance(widget, Entry):
                        try:
                            widget.delete(widget.index("sel.first"), widget.index("sel.last"))
                        except:
                            pass
                        widget.insert(INSERT, text_to_insert)
                        if widget == link:
                            result = get_api(link.get())
                            if on_link_paste:
                                on_link_paste(result)
                except Exception:
                    pass
                return "break"

            elif keycode == 88:  # Ctrl+X
                try:
                    if isinstance(widget, Text):
                        text = widget.get("sel.first", "sel.last")
                        widget.delete("sel.first", "sel.last")
                    elif isinstance(widget, Entry):
                        text = widget.selection_get()
                        sel_start = widget.index("sel.first")
                        sel_end = widget.index("sel.last")
                        widget.delete(sel_start, sel_end)
                    else:
                        text = ''
                    widget.clipboard_clear()
                    widget.clipboard_append(text)
                except Exception:
                    pass
                return "break"

            elif keycode == 90:  # Ctrl+Z
                try:
                    widget.edit_undo()
                except Exception:
                    pass
                return "break"

            elif keycode == 89:  # Ctrl+Y
                try:
                    widget.edit_redo()
                except Exception:
                    pass
                return "break"

    def center_text(event=None):
        tom_number_entry.tag_add('center', "1.0", "end")

    WIDTH = 1000
    HEIGHT = 600

    root = Tk()
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = (screen_width // 2) - (WIDTH // 2)
    y = (screen_height // 2) - (HEIGHT // 2)
    root.resizable(False, False)
    root.geometry(f'{WIDTH}x{HEIGHT}+{x}+{y}')
    root.title('// serpentia.dev //')
    root.config(bg="#0A0A0A")

    manga_img = load_img('source/manga_logo.png', (123, 34))
    serpentia_img = load_img('source/serpentia_logo.png', (123, 34))

    canvas = Canvas(root, bg="#0A0A0A", highlightthickness=0, width=WIDTH, height=HEIGHT)
    canvas.pack()

    upper = Label(root, bg='#252525', font=('Arial', 17))
    manga_logo = Label(root, image=manga_img)
    serpentia_logo = Label(root, image=serpentia_img)
    up_line = Canvas(root, bg='#505050', highlightthickness=0)
    link = Entry(root, bg='#212121', font=('Arial', 14), fg='#fff', justify='center', insertbackground='#cc7d09',
                 selectbackground='#a15b00')
    manga_name = Entry(root, bg='#252527', font=('Arial', 14), fg='#fff', justify='center', bd=0,
                       insertbackground='#cc7d09', selectbackground='#a15b00')
    tom_number_label = Label(root, bg='#252527', font=('Arial', 14), fg='#fff', text='Том\tГлава')
    logs_entry = Text(root, bg='#252527', font=('Arial', 14), fg='#fff', bd=0, selectbackground='#a15b00')
    tom_number_entry = Text(root, bg='#252527', font=('Arial', 14), fg='#fff', insertbackground='#cc7d09',
                            selectbackground='#a15b00')
    tom_number_button = Button(root, bg='#252527', font=('Arial', 14), fg='#fff', text='—   —   —   —   —',
                               command=lambda: create_child(root, tom_number_entry))
    start_button = Button(root, bg='#252527', font=('Arial', 14), fg='#fff', text='с к а ч а т ь')
    start_button.config(command=lambda: handle_download(link, manga_name, tom_number_entry, start_button))
    down_line = Canvas(root, bg='#505050', highlightthickness=0)

    canvas.create_window(0, 0, width=1000, height=44, anchor='nw', window=upper)
    canvas.create_window(10, 10, width=123, height=34, anchor='nw', window=manga_logo)
    canvas.create_window(867, 10, width=123, height=34, anchor='nw', window=serpentia_logo)
    canvas.create_window(0, 41, width=1000, height=1, anchor='nw', window=up_line)
    canvas.create_window(143, 7, width=714, height=34, anchor='nw', window=link)
    canvas.create_window(10, 54, width=778, height=33, anchor='nw', window=manga_name)
    canvas.create_window(798, 54, width=192, height=33, anchor='nw', window=tom_number_label)
    canvas.create_window(10, 97, width=778, height=449, anchor='nw', window=logs_entry)
    canvas.create_window(798, 87, width=192, height=437, anchor='nw', window=tom_number_entry)
    canvas.create_window(798, 524, width=192, height=22, anchor='nw', window=tom_number_button)
    canvas.create_window(10, 556, width=980, height=34, anchor='nw', window=start_button)
    canvas.create_window(0, 556, width=1000, height=1, anchor='nw', window=down_line)
    manga_logo.image = manga_img
    serpentia_logo.image = serpentia_img
    tom_number_entry.tag_configure('center', justify='center')
    link.bind('<KeyPress>', handle_ctrl)
    manga_name.bind('<KeyPress>', handle_ctrl)
    logs_entry.bind('<KeyPress>', handle_ctrl)
    tom_number_entry.bind('<KeyPress>', handle_ctrl)
    link.bind('<Return>', on_enter)

    tom_number_entry.bind('<KeyRelease>', center_text)
    center_text()

    widgets = {'link': link, 'manga_name': manga_name, 'logs': logs_entry, 'tom_number': tom_number_entry}

    return root, widgets
