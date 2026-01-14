from tkinter import *
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk

root = Tk()
root.title("BMI Hesaplayıcı")
root.geometry("470x580+300+200")
root.resizable(False, False)
root.configure(bg="#f0f1f5")

# ================== FLOAT GİRİŞ ==================
def only_float(text):
    if text == "":
        return True
    try:
        float(text)
        return True
    except ValueError:
        return False

vcmd = (root.register(only_float), "%P")

# ================== DEĞİŞKENLER ==================
Height = StringVar()
Weight = StringVar()
current_height = DoubleVar()
current_weight = DoubleVar()

# ================== BMI ==================
def BMI():
    try:
        h = float(Height.get())
        w = float(Weight.get())
        m = h / 100
        bmi = round(w / (m ** 2), 1)
        label1.config(text=bmi)

        if bmi < 18.5:
            label2.config(text="Zayıf")
            label3.config(
                text="Vücut ağırlığınız idealin altındadır.\n"
                     "Bağışıklık sistemi zayıflayabilir.\n"
                     "Dengeli ve yeterli beslenme önerilir."
            )
        elif 18.5 <= bmi < 25:
            label2.config(text="Normal")
            label3.config(
                text="Boyunuza göre sağlıklı bir kilodasınız.\n"
                     "Bu durumu korumak için dengeli beslenin\n"
                     "ve düzenli fiziksel aktivite yapın."
            )
        elif 25 <= bmi < 30:
            label2.config(text="Fazla Kilolu")
            label3.config(
                text="Vücut ağırlığınız idealin üzerindedir.\n"
                     "Kalp, eklem ve metabolik riskler artabilir.\n"
                     "Yaşam tarzı değişiklikleri önerilir."
            )
        else:
            label2.config(text="Obez")
            label3.config(
                text="Obezite ciddi sağlık riskleri taşır.\n"
                     "Diyabet, tansiyon ve kalp hastalıkları\n"
                     "riski yüksektir. Uzman desteği önerilir."
            )
    except:
        label2.config(text="Hata")
        label3.config(text="Lütfen geçerli sayılar giriniz.")

# ================== ADAM GÜNCELLE ==================
def update_man(height, weight):
    base_width = 40
    base_height = 80

    width = int(base_width + (weight / 6))
    height_px = int(base_height + (height / 2))

    img = Image.open("Image/man.png")
    resized = img.resize((width, height_px))
    photo = ImageTk.PhotoImage(resized)

    man_label.config(image=photo)
    man_label.image = photo
    man_label.place(x=70, y=550 - height_px)

def slider_height_changed(value):
    Height.set(f"{float(value):.1f}")
    current_height.set(float(value))
    update_man(float(value), current_weight.get())

def slider_weight_changed(value):
    Weight.set(f"{float(value):.1f}")
    current_weight.set(float(value))
    update_man(current_height.get(), float(value))

def entry_height_enter(event):
    try:
        val = float(Height.get())
        current_height.set(val)
        update_man(val, current_weight.get())
    except:
        pass

def entry_weight_enter(event):
    try:
        val = float(Weight.get())
        current_weight.set(val)
        update_man(current_height.get(), val)
    except:
        pass

# ================== GÖRSELLER ==================
image_icon = PhotoImage(file="Image/icon.png")
root.iconphoto(False, image_icon)

top = PhotoImage(file="Image/top.png")
Label(root, image=top, bg="#f0f1f5").place(x=-10, y=-10)

Label(root, width=72, height=18, bg="lightblue").pack(side=BOTTOM)

# Boy ölçer
scale_img = PhotoImage(file="Image/scale.png")
Label(root, image=scale_img, bg="lightblue").place(x=20, y=310)

# ================== BOY ==================
Label(root, text="BOY (cm)", font="arial 12 bold", bg="#f0f1f5").place(x=60, y=120)

height_entry = Entry(
    root, textvariable=Height, width=5,
    font=('arial', 30), justify=CENTER,
    bg="#f0f1f5", bd=0,
    highlightthickness=0,
    insertbackground="black",
    validate="key", validatecommand=vcmd
)
height_entry.place(x=35, y=160)
height_entry.bind("<Return>", entry_height_enter)

slider_height = ttk.Scale(
    root, from_=0, to=220,
    variable=current_height,
    command=slider_height_changed
)
slider_height.place(x=80, y=250)

# ================== KİLO ==================
Label(root, text="KİLO (kg)", font="arial 12 bold", bg="#f0f1f5").place(x=280, y=120)

weight_entry = Entry(
    root, textvariable=Weight, width=5,
    font=('arial', 30), justify=CENTER,
    bg="#f0f1f5", bd=0,
    highlightthickness=0,
    insertbackground="black",
    validate="key", validatecommand=vcmd
)
weight_entry.place(x=255, y=160)
weight_entry.bind("<Return>", entry_weight_enter)

slider_weight = ttk.Scale(
    root, from_=0, to=200,
    variable=current_weight,
    command=slider_weight_changed
)
slider_weight.place(x=300, y=250)

# ================== ADAM ==================
man_label = Label(root, bg="lightblue")
man_label.place(x=70, y=530)

# ================== SONUÇ ==================
Button(
    root, text="Raporu Gör",
    width=15, height=2,
    font="arial 10 bold",
    bg="#1f6e68", fg="white",
    command=BMI
).place(x=280, y=340)

label1 = Label(root, font="arial 40 bold", bg="lightblue", fg="white")
label1.place(x=125, y=305)

label2 = Label(root, font="arial 20 bold", bg="lightblue", fg="#3b3a3a")
label2.place(x=280, y=430)

label3 = Label(root, font="arial 10", bg="lightblue")
label3.place(x=200, y=500)

root.mainloop()
