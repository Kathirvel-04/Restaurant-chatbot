import turtle
import mysql.connector
import tkinter as tk
from tkinter import messagebox

# Connect to MySQL
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",  # Replace with your MySQL username
        password="Kathir@4406",  # Replace with your MySQL password
        database="restaurant_chatbot"
    )

# Function to get a response from the database
def get_response(user_question):
    conn = connect_db()
    cursor = conn.cursor()
    query = "SELECT answer FROM responses WHERE question = %s"
    cursor.execute(query, (user_question,))
    result = cursor.fetchone()
    conn.close()
    return result[0] if result else "Sorry, I don't have an answer for that."

# Function to fetch and display menu in table format
def show_menu():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute("SELECT item_name, price FROM menu")
    menu_items = cursor.fetchall()
    conn.close()
    
    if not menu_items:
        menu_text = "No menu items available."
    else:
        menu_text = "\nItem Name       | Price ($)\n" + "-"*30 + "\n"
        for item, price in menu_items:
            menu_text += f"{item.ljust(15)} | {price:.2f}\n"
    
    chat_writer.clear()
    chat_writer.goto(-188,-10)
    chat_writer.color("Green")
    chat_writer.write(menu_text, font=("Comic Sans MS", 18, "bold"))

# Function to open ask question popup
def ask_question():
    def get_answer():
        user_question = entry.get().strip()
        if user_question:
            chatbot_response = get_response(user_question)
            messagebox.showinfo("Chatbot Response", chatbot_response)
        popup.destroy()
    
    popup = tk.Tk()
    popup.title("Ask a Question")
    tk.Label(popup, text="Enter your question:", font=("Comic Sans MS", 14, "bold")).pack()
    entry = tk.Entry(popup, width=50)
    entry.pack()
    tk.Button(popup, text="Submit", font=("Comic Sans MS", 14, "bold"), command=get_answer).pack()
    popup.mainloop()

# Setting up Turtle screen
screen = turtle.Screen()
screen.title("Restaurant Chatbot")
screen.setup(width=500, height=500)
screen.bgpic("bg.gif")  # Set background image

# Chat display
chat_writer = turtle.Turtle()
chat_writer.hideturtle()
chat_writer.penup()
chat_writer.goto(-180, 100)
chat_writer.color("black")

# Ask Question button (Bottom Left)
ask_button = turtle.Turtle()
ask_button.penup()
ask_button.goto(-150,-180)
ask_button.color("red")
ask_button.write("Ask Question", align="center", font=("Comic Sans MS", 18, "bold"))
ask_button.onclick(lambda x, y: ask_question())

# Show Menu button (Bottom Right)
menu_button = turtle.Turtle()
menu_button.penup()
menu_button.goto(150, -180)
menu_button.color("blue")
menu_button.write("Show Menu", align="center", font=("Comic Sans MS", 18, "bold"))
menu_button.onclick(lambda x, y: show_menu())

# Keep the window open
turtle.mainloop()
