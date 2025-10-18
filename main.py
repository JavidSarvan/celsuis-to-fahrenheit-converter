from tkinter import*
import tkinter.font as font

def convert():
    temp_celsuis = celsuis_value.get()

    if (temp_celsuis.replace('.','',1).isdigit()):
        error_msg.grid_forget()
        temp_fahrenheit= (float(temp_celsuis) * 9/5) + 32
        output_fahrenheit.config(text = 'Tempreture in Fahrenheit : ' + str(temp_fahrenheit))
    else:
        error_msg.grid(row=1, column=1)

my_window = Tk()
my_window.title("celsuis to farenheit converter")

description = Label(text = 'Celsuis -> Fahrenheit', font=font.Font(size = 20), fg= "grey")
description.pack()

frame = Frame(my_window)
frame.pack(pady = 20)

message_one = Label(frame,text='Enter Tempreture in Celsuis : ', font= font.Font(size = 20),fg= "grey")
message_one.grid(row = 0, column = 0)

celsuis_value= Entry(frame)
celsuis_value.grid(row = 0, column = 1)

error_msg=Label(frame, text= 'Please enter valid input...', font= font.Font(size = 8), fg = 'red')

output_fahrenheit = Label(frame, font = font.Font(size = 12))
output_fahrenheit.grid(row = 2, column=0, columnspan=2, pady = 10)

submit_btn = Button(frame,text = 'Convert', width = 30, fg = "black", bg="light green", bd = 0 , padx = 20, pady = 10, command = convert)
submit_btn.grid(row = 3, column = 0, columnspan= 2, pady= 10)

my_window.geometry('500x250')
my_window.mainloop()

