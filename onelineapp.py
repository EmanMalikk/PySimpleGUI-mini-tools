import PySimpleGUI as sg

sg.theme('ghfgcgvn')
print(sg.Window('one line app',[[sg.Input(),sg.Button('ok'),sg.Button('cancel')]]).read())