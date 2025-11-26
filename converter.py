import PySimpleGUI as sg

layout=[
    [sg.Input(key='-INPUT-'),
    sg.Spin(['km to miles','kg to pounds','minutes to seconds'],key='-UNIT-'),
    sg.Button('Convert',key='-CONVERT-')],
    [sg.Text('Output',key='-OUTPUT-')]
]
window=sg.Window('converter',layout)

while True:
    event,values=window.read()
    if event==sg.WIN_CLOSED:
        break
    if event=='-CONVERT-':
        input_value=values['-INPUT-']
        if input_value.isnumeric():
            match values['-UNIT-']:
              case 'km to miles':
                output= round(float(input_value)*0.6214,2)
                output_string=f"{input_value} km to {output} miles"
              case 'kg to pounds':
                output= round(float(input_value)*2.20462)
                output_string=f"{input_value} kg to {output} pounds"
              case 'minutes to seconds':
                output= round(float(input_value)*60,2)
                output_string=f"{input_value} minutes to {output} seconds"
            window['-OUTPUT-'].update(output_string)
        else:
            window['-OUTPUT-'].update("PLEASE ENTER A NUMBER")
     
window.close()        


