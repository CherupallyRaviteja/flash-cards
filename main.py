from tkinter import *
import time
import random
import pandas
BACKGROUND_COLOR = "#B1DDC6"
BACK_CARD_COLOR = "#91C2AF"
size=102
data=pandas.read_csv("french_words.csv")
englist=data.English.to_list()
frenlist=data.French.to_list()
engword=frenword=""
indx=0
def change_white():
    global frenword
    canvas.create_image(400,263,image=whitecard)
    lang.config(text="French",bg="white")
    word.config(text=frenword,bg="white")
    window.after(3000,change_blue)
def change_blue():
    global engword
    canvas.create_image(400,263,image=bluecard)
    lang.config(text="English",bg=BACK_CARD_COLOR,)
    word.config(text=engword,bg=BACK_CARD_COLOR)
def button_ok():
    global indx,size
    englist.remove(englist[indx])
    frenlist.remove(frenlist[indx])
    size-=1
    chooseword()
def chooseword():
    global engword,frenword,indx,size
    indx=random.randint(2,size)
    engword=englist[indx]
    frenword=frenlist[indx]
    change_white()
window=Tk()
window.minsize(600,600)
window.title("Flash Card")
window.config(bg=BACKGROUND_COLOR,padx=50,pady=50)
bluecard=PhotoImage(file="card_back.png")
whitecard=PhotoImage(file="card_front.png")
canvas=Canvas(width=800,height=526,bg=BACKGROUND_COLOR,highlightthickness=0)
canvas.create_image(400,263,image=bluecard)
canvas.grid(row=0,column=1,rowspan=2)
lang=Label(text="English",bg=BACK_CARD_COLOR,font=("Arial",20,"bold"))
lang.grid(row=0,column=1)
word=Label(text="Word",bg=BACK_CARD_COLOR,font=("Arial",20,"bold"))
word.grid(row=1,column=1,sticky="n")
right_img=PhotoImage(file="right.png")
right=Button(image=right_img,command=button_ok)
right.grid(row=2,column=2)
wrong_img=PhotoImage(file="wrong.png")
wrong=Button(image=wrong_img,command=chooseword)
wrong.grid(row=2,column=0)
chooseword()
window.mainloop()