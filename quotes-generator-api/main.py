from tkinter import *
import requests
from random import choice


def get_quote():
    response = requests.get(url="https://philosophyapi.pythonanywhere.com/api/philosophers/?search=Ren%C3%A9%20Descartes")
    if response.status_code == requests.codes.ok:
        data = response.json()
        print(type(data))
        quotes = data["results"][0]["ideas"]
        canvas.itemconfig(quote_text, text=choice(quotes)) # Return random quote of Rene Decartes
    else:
        print("Error:", response.status_code, response.text)


window = Tk()
window.title("René Says...")
window.config(padx=50, pady=50)

canvas = Canvas(width=300, height=414)
background_img = PhotoImage(file="background.png")
canvas.create_image(150, 207, image=background_img)
quote_text = canvas.create_text(150, 207, text="Quote Goes HERE", width=250, font=("Arial", 20, "bold"), fill="white")
canvas.grid(row=0, column=0)

rene_img = PhotoImage(file="rene_3.png")
rene_button = Button(image=rene_img, highlightthickness=0, command=get_quote, cursor="hand2")
rene_button.grid(row=1, column=0)

window.wm_iconphoto(True, rene_img)



window.mainloop()