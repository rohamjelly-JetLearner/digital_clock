from tkinter import *
from time import strftime

root=Tk()
root.geometry('228x50')
root.config(bg='green')
root.title('CLOCK')

def time():
    d_time=strftime('%H:%M:%S:%p')
    day_month=strftime('%Y-%m-%d')
    day.config(text=day_month)
    day.after(1000,time)
    clock_time.config(text=d_time)
    clock_time.after(1000,time)



day=Label(root,font=('Times New Roman',15,'bold'),fg='light blue')
day.pack()
clock_time=Label(root,font=('Times New Roman',15,'bold'),fg='light blue')
clock_time.pack()
time()




root.mainloop()