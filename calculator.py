import PySimpleGUI as sg

def create_window(theme):
    sg.theme(theme)
    sg.set_options(font='Franklin 14',button_element_size=(6,3))
    button_size=(6,3)
    layout=[
        [sg.Text('',font=('Franklin 14'),justification='right',pad=(10,20),expand_x=True,right_click_menu=theme_menu,key='-TEXT-')],
        [sg.Button('(',size=button_size),sg.Button(')',size=button_size),sg.Button('%',size=button_size),sg.Button('/',size=button_size)],
        [sg.Button(7,size=button_size),sg.Button(8,size=button_size),sg.Button(9,size=button_size),sg.Button('*',size=button_size)],
        [sg.Button(4,size=button_size),sg.Button(5,size=button_size),sg.Button(6,size=button_size),sg.Button('-',size=button_size)],
        [sg.Button(1,size=button_size),sg.Button(2,size=button_size),sg.Button(3,size=button_size),sg.Button('+',size=button_size)],
        [sg.Button('**',size=button_size),sg.Button(0,size=button_size),sg.Button('//',size=button_size),sg.Button('.',size=button_size)],
        [sg.Button('=', expand_x=True),sg.Button('Clear',expand_x=True)]
    ]

    return sg.Window('CALCULATOR',layout)

theme_menu=['menu',['dark','green','pink','blue','yellow','random']]
window=create_window('dark')

current_number=[]
full_operation=[]

while True:
    event,values=window.read()
    if event == sg.WIN_CLOSED:
        break
    if event in theme_menu[1]:
        window.close()
        window=create_window(event)

    if event in ['0','1','2','3','4','5','6','7','8','9','.']:
        current_number.append(event)
        num_string=''.join(current_number)
        window['-TEXT-'].update(num_string)

    if event in ['+','-','/','*','**','//','%','()']:
        full_operation.append(''.join(current_number))
        current_number=[]
        full_operation.append(event)
        window['-TEXT-'].update('')

    if event =='Clear':
        current_number=[]
        full_operation=[]
        window['-TEXT-'].update('')

    if event =='=':
        full_operation.append(''.join(current_number))
        result= eval(''.join(full_operation))
        window['-TEXT-'].update(result)
        full_operation=[]

window.close()


