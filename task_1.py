from tkinter import *
import requests
from PIL import Image, ImageTk
import io

root = Tk()


def get_weather():
    city = cityField.get()

    key = '97331aefada5ffbab5e196260662211d'
    url = 'https://api.openweathermap.org/data/2.5/weather'
    params = {'APPID': key, 'q': city, 'units': 'imperial'}
    result = requests.get(url, params=params)
    weather = result.json()

    icon_code = weather['weather'][0]['icon']
    icon_url = f'https://openweathermap.org/img/wn/{icon_code}.png'
    icon_response = requests.get(icon_url)
    icon_image = Image.open(io.BytesIO(icon_response.content))
    icon_photo = ImageTk.PhotoImage(icon_image)

    icon_label.config(image=icon_photo)
    icon_label.image = icon_photo

    info['text'] = f"{weather['name']}: {weather['main']['temp']}"


root['bg'] = '#fafafa'
root.title('Weather Report')
root.geometry('300x350')

root.resizable(width=False, height=False)

frame_top = Frame(root, bg='#ffb700', bd=5)
frame_top.place(relx=0.15, rely=0.55, relwidth=0.7)

frame_bottom = Frame(root, bg='#ffb700', bd=5)
frame_bottom.place(relx=0.15, rely=0.15, relwidth=0.7, height=140)

icon_label = Label(root, bg='#ffb700')
icon_label.place(relx=0.5, rely=0.4, anchor='center')

cityField = Entry(frame_bottom, bg='white')
cityField.pack()

btn = Button(frame_top, text='Посмотреть погоду', command=get_weather)
btn.pack()

info = Label(frame_bottom, text='Информация о погоде')
info.pack()

root.mainloop()