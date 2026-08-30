from modules.gui import create_root


def on_link_paste(api_result):
    widgets['manga_name'].delete(0, 'end')
    if api_result.get('manga_name'):
        widgets['manga_name'].insert(0, api_result['manga_name'])
    else:
        widgets['manga_name'].insert(0, api_result['error'])


root, widgets = create_root(on_link_paste)
root.mainloop()
