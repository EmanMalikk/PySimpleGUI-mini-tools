import PySimpleGUI as sg
from pathlib import Path

smileys=[
    'happy',[':)',':D','xD'],
    'sad',[':(',':<'],
    'other',['<3']
]
smiley_events= smileys[1] + smileys[3] + smileys[5]

menu_layout=[
    ['File',['Open','Save','---','Exit']],
    ['Tool',['Word Count']],
    ['Add',smileys]
]
sg.theme('GrayGrayGray')
layout=[
    [sg.Menu(menu_layout)],
    [sg.Text('Untitled',key='-DOCNAME-')],
    [sg.Multiline(size=(40,30),key='-TEXTBOX-',no_scrollbar=False)]
]
window=sg.Window('TEXTEDITOR',layout)

while True:
    event,values=window.read()
    if event==sg.WIN_CLOSED:
        break
    if event=='Open':
        file_path=sg.popup_get_file('open',no_window=True)
        if file_path:
            file=Path(file_path)
            window['-TEXTBOX-'].update(file.read_text())
            window['-DOCNAME-'].update(file_path.split('/')[-1])

    if event=='Save':
         file_path=sg.popup_get_file('save  as',save_as=True,no_window=True)  + '.txt'
         file=Path(file_path)
         file.write_text(values['-TEXTBOX-'])
         window['-DOCNAME-'].update(file_path.split('/')[-1])

    if event=='Word Count':
        full_text=values['-TEXTBOX-']
        clean_text=full_text.replace('\n',' ').split(' ')
        word_count=len(clean_text)
        character_count=len(''.join(clean_text))
        sg.popup(f'words:{word_count}\ncharacters:{character_count}')

    if event in smiley_events:
        current_text=values['-TEXTBOX-']
        new_text=current_text + ' ' + event
        window['-TEXTBOX-'].update(new_text)

window.close()
