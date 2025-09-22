import tkinter as tk
root=tk.Tk()
root.title('Color Changer App')
root.geometry('500x500')
def change_color(color):
    root.configure(bg=color)
label=tk.Label(root,text='Click on the buttons to change background color')
label.place(x=100,y=0)

button=tk.Button(root,text='Red',bg='red',command=lambda: change_color('red'))
button.place(x=50,y=50)
button2=tk.Button(root,text='Blue',bg='blue',command=lambda: change_color('blue'))
button2.place(x=125,y=50)
button3=tk.Button(root,text='Green',bg='green',command=lambda: change_color('green'))
button3.place(x=200,y=50)
button4=tk.Button(root,text='Yellow',bg='yellow',command=lambda: change_color('yellow'))
button4.place(x=275,y=50)
button5=tk.Button(root,text='White',bg='white',command=lambda: change_color('white'))
button5.place(x=350,y=50)



root.mainloop()