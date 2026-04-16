import tkinter

def calculate_bmi():
    try:
        weight = float(weight_entry.get())
        height_cm = float(height_entry.get())

        height_m = height_cm / 100
        bmi = weight / (height_m ** 2)

        if bmi < 18.5:
            category = "Underweight"
        elif 18.5 <= bmi < 25:
            category = "Normal"
        elif 25 <= bmi < 30:
            category = "Overweight"
        else:
            category = "Obese"
        result_label.config(
            text=f"Your BMI is {bmi:.2f}. You are {category}"
        )

    except ValueError:
        result_label.config(text="Please enter a number!")


window = tkinter.Tk()
window.title("BMI Calculator")
window.minsize(250, 250)

label1 = tkinter.Label(window, text="Enter Your Weight (kg)")
label1.config(padx=10, pady=10)
label1.pack()
weight_entry = tkinter.Entry(window , width=15)
weight_entry.pack()

label2 = tkinter.Label(window, text="Enter Your Height (cm)")
label2.config(padx=10, pady=10)
label2.pack()
height_entry = tkinter.Entry(window, width=15)
height_entry.pack()
height_entry.pack()

tkinter.Button(window, text="Calculate", command=calculate_bmi).pack(pady=10)

result_label = tkinter.Label(window, text="")
result_label.pack(pady=10)

window.mainloop()

