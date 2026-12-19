from tkinter import *

# converter
def miles_to_km():
    miles = float(miles_input.get())
    km = miles * 1.609
    km_result_label.config(text=f"{km}")

# Title
window = Tk()
window.title("Miles to Km Converter")
window.config(padx=20, pady=20)

# for row 0
miles_label = Label(text= "Miles")
miles_label.grid(column= 2,row=0)

miles_input = Entry(width=7)
miles_input.grid(column=1, row=0)

#for row 1
is_equal_label = Label(text= "is equal to ")
is_equal_label.grid(column= 0,row=1)

km_result_label = Label(text= "0")
km_result_label.grid(column= 1,row=1)

km_label = Label(text= " Km")
km_label.grid(column= 2,row=1)

# for row 3
button =Button(text="Calculate", command=miles_to_km)
button.grid(column=1, row=3)




window.mainloop()