import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",  # Replace with your MySQL username
    password="Kathir@4406",  # Replace with your MySQL password
    database="restaurant_chatbot"
)

cursor = conn.cursor()

# Function to get a response from the database
def get_response(user_question):
    query = "SELECT answer FROM responses WHERE question = %s"
    cursor.execute(query, (user_question,))
    result = cursor.fetchone()
    
    if result:
        return result[0]  # Return the answer from the database
    else:
        return "Sorry, I don't have an answer for that."

# Function to add a menu item to the database
def add_menu_item(item_name, price):
    query = "INSERT INTO menu (item_name, price) VALUES (%s, %s)"
    cursor.execute(query, (item_name, price))
    conn.commit()
    return f"Menu item '{item_name}' added successfully."

# Testing
if __name__ == "__main__":
    while True:
        user_input = input("Ask a question (or type 'exit' to quit): ").strip().lower()
        if user_input == "exit":
            break
        elif user_input.startswith("add menu"):
            _, item_name, price = user_input.split(",")  # Example: add menu,Pizza,12.99
            print(add_menu_item(item_name.strip(), float(price.strip())))
        else:
            print(get_response(user_input))

cursor.close()
conn.close()
