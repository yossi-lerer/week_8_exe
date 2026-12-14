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
            ("aery poter", "elen", 20, 13, "sr"),
            ("what is your problem ", "mosh", 50, 13, "sr"),
            ("stop maiking it", "yossi", 50, 13, "sr"),
            ("become a software developer", "haim", 50, 13, "sr")
          ]
    sql_query(sql, val, commit=True, executemany=True)
