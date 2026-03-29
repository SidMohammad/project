from tkinter import *
import pymysql

main = Tk()
main.title("Car Showroom App")
main.geometry("450x350")
main.configure(bg="#2c3e50") 

def addData():
    car_brand = brand_entry.get()
    car_model = model_entry.get()
    car_year = year_entry.get()
    car_price = price_entry.get()

    connection = pymysql.connect(
        host="localhost",
        user="root",
        password=""
    )
    cursor = connection.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS showroom_db")
    cursor.execute("USE showroom_db")
    cursor.execute("""CREATE TABLE IF NOT EXISTS cars
                  (
                  id int AUTO_INCREMENT,
                  Brand varchar(100),
                  Model varchar(100),
                  Year int,
                  Price varchar(100),
                  PRIMARY KEY(id)
                  )""")
    
    query = "INSERT INTO cars(Brand, Model, Year, Price) VALUES(%s, %s, %s, %s)"
    val = (car_brand, car_model, car_year, car_price)
    cursor.execute(query, val)
    connection.commit()
    
    brand_entry.delete(0, END)
    model_entry.delete(0, END)
    year_entry.delete(0, END)
    price_entry.get()

lbl1 = Label(main, text="Car Management System", font=("Helvetica", 18, "bold"), 
             bg="#2c3e50", fg="#ecf0f1", pady=20)
lbl1.grid(row=1, column=1, columnspan=2)

Label(main, text="Brand:", bg="#2c3e50", fg="white", font=("Arial", 10, "bold")).grid(row=3, column=1, pady=5)
brand_entry = Entry(main, bg="#ecf0f1")
brand_entry.grid(row=3, column=2, pady=5)

Label(main, text="Model:", bg="#2c3e50", fg="white", font=("Arial", 10, "bold")).grid(row=4, column=1, pady=5)
model_entry = Entry(main, bg="#ecf0f1")
model_entry.grid(row=4, column=2, pady=5)

Label(main, text="Year:", bg="#2c3e50", fg="white", font=("Arial", 10, "bold")).grid(row=5, column=1, pady=5)
year_entry = Entry(main, bg="#ecf0f1")
year_entry.grid(row=5, column=2, pady=5)

Label(main, text="Price:", bg="#2c3e50", fg="white", font=("Arial", 10, "bold")).grid(row=6, column=1, pady=5)
price_entry = Entry(main, bg="#ecf0f1")
price_entry.grid(row=6, column=2, pady=5)

btn = Button(main, text="Add Car to Stock", command=addData, 
             bg="#27ae60", fg="white", font=("Arial", 10, "bold"), width=15)
btn.grid(row=7, column=2, pady=20)

main.mainloop()