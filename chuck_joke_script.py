import tkinter as tk
import requests

def get_chuck_joke():
    response = requests.get("https://api.chucknorris.io/jokes/random")
    joke = response.json()
    label.config(text=joke["value"])

window = tk.Tk()
window.title("Chuck Norris Jokes")
window.geometry("400x200")

label = tk.Label(window, text="Click the button", font=("Arial", 12), wraplength=370)
label.pack(pady=20)

button = tk.Button(window, text="New joke", command=get_chuck_joke)
button.pack()

window.mainloop()