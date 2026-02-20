import tkinter as tk
from tkinter import messagebox
import requests
from PIL import ImageTk, Image
import io

root = tk.Tk()
root.title("Коты и собаки")
root.geometry("500x600")

photo_label = tk.Label(root)
photo_label.pack(pady=20, fill="both", expand=True)

def get_cat():
    try:
        r = requests.get("https://api.thecatapi.com/v1/images/search")
        url = r.json()[0]["url"]

        img_data = requests.get(url).content
        img = Image.open(io.BytesIO(img_data))
        img = img.resize((400, 400))
        photo = ImageTk.PhotoImage(img)
        photo_label.config(image=photo)
        photo_label.image = photo
    except:
        messagebox.showerror("Ошибка", "Не получилось показать кота")


def get_dog():
    try:
        r = requests.get("https://dog.ceo/api/breeds/image/random")
        url = r.json()["message"]

        img_data = requests.get(url).content
        img = Image.open(io.BytesIO(img_data))
        img = img.resize((400, 400))
        photo = ImageTk.PhotoImage(img)
        photo_label.config(image=photo)
        photo_label.image = photo
    except:
        messagebox.showerror("Ошибка", "Не получилось показать собаку")


tk.Button(root, text="Получить котика", command=get_cat, width=20).pack(pady=10)
tk.Button(root, text="Получить собаку", command=get_dog, width=20).pack(pady=10)

root.mainloop()