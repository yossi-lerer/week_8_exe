import mysql.connector # type: ignore

def connection():
  mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="kodkod",
    port=3306,
    db = "school"
  )
  return mydb

def sql_query(query, data=(), commit=None, executemany=None, lastrowid=None):
  try:
    mydb = connection()
    mycursor = mydb.cursor(dictionary=True)
    if executemany:
      mycursor.executemany(query, data)
    else:
      mycursor.execute(query, data)
    if commit:
      mydb.commit()
    if lastrowid:
      return mycursor.lastrowid
    return mycursor.fetchall()
  finally:
    mydb.close()


def configuration_db():
  sql_query('''
  CREATE TABLE IF NOT EXISTS students (
id INT AUTO_INCREMENT PRIMARY KEY,
name VARCHAR(100) NOT NULL,
author VARCHAR(100) NOT NULL,
price  DECIMAL NOT NULL,
stock INT NOT NULL,
category  VARCHAR(100) NOT NULL
);
''', commit=True)
  if sql_query("SELECT * FROM students LIMIT 100") == []:
    sql = "INSERT INTO students (name, author, price, stock, category) VALUES (%s, %s, %s, %s, %s)"
    val = [
            ("the easy way to stop smoking", "elen car", 50, 13, "sr"),
            ("Clean Code", "elen", 20, 13, "sr"),
            ("what is your problem ", "Robert Martin", 120, 8, "programming"),
            ("The Hobbit", "J.R.R. Tolkien", 75.5, 3, "fiction"),
            ("become a software developer", "haim", 50, 13, "programming")
          ]
    sql_query(sql, val, commit=True, executemany=True)
