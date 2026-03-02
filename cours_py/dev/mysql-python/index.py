
import mysql.connector
connection = mysql.connector.connect(
    host ="localhost",
    user ="pythonuser",
    password ="Python@123",
    database ="testdb"
)

if connection.is_connected():
    print("Connected to mysql database")

def create_user(name, email, age):
    cursor = connection.cursor()
    query = "insert into users (name, email, age) values (%s, %s, %s)"

    cursor.execute(query, (name, email, age))
    connection.commit()
    # print(f"User {name} added successfully.")

# create_user('jules','sb@gmail.com',25)
connection.close

def read_users():
    cursor = connection.cursor()
    query = "select * from users"
    cursor.execute(query)
    return cursor.fetchall()

read_users()
connection.close


def update_user(user_id, name=None, email=None, age=None):
    cursor = connection.cursor()
    updates = []
    if name:
        updates.append(f"name = '{name}'")
    if email:
        updates.append(f"email = '{email}'")
    if age:
        updates.append(f"age = {age}")
    if updates:
        query = f"update users set {','.join(updates)} where id = {user_id}"
        cursor.execute(query)
        connection.commit()
# update_user(1, name='jules', age= 25)
connection.close


def delete_user(user_id):
    cursor = connection.cursor()
    query = " delete from users where id = %s"
    cursor.execute(query, (user_id,))
    connection.commit()
# delete_user(10)

connection.close