import mysql.connector

mydb = mysql.connector.connect(
    host ="localhost",
    user ="root",
    passwd="12345",
    database = "testdb"
    )

print(mydb)

my_cursor = mydb.cursor()

#create Databse
# my_cursor.execute("CREATE DATABASE testdb")

#show databases
# my_cursor.execute("show databases")
    
# print(my_cursor)
# for db in my_cursor:
#     print(db)
#     print(db[0])


#create table
# my_cursor.execute("CREATE TABLE user(name VARCHAR(255), email VARCHAR(255), age INT(10), user_id  INTEGER AUTO_INCREMENT PRIMARY KEY)")
# my_cursor.execute("SHOW TABLES")
# for table in my_cursor:
#     print(table[0])

# Insert for one record
# sqlStuff = "INSERT INTO user1 (name, email, age) VALUES(%s, %s, %s)"
# record1 =("john","john@gmail.com", 40)

# my_cursor.execute(sqlStuff, record1)
# mydb.commit()

#insert for multiple Records
# sqlStuff ="INSERT INTO user1 (name, email, age) VALUES (%s, %s, %s)"
# records =[
#     ("Tim", "tim@tim.com", 32),
#     ("Mary", "mary@maary.com", 23),
#     ("Steve", "Steve@st.com", 12)
# ]
# my_cursor.executemany(sqlStuff, records)
# mydb.commit()

# my_cursor.execute("SELECT * FROM user1")
# result = my_cursor.fetchall()
# print("Name\tEMAIL\t\t\tAGE\tID")
# print("----\t----\t\t\t---\t---")
# for row in result:
#     # print(row[0])
#     print(row[0] +"\t%s" %row[1] +"\t\t%s" %row[2] + "\t%s" %row[3] )


# # For one value
# my_cursor.execute("SELECT * FROM user1")
# result = my_cursor.fetchone()
# for row in result:
#     print(row)

#where clause

# my_cursor.execute("SELECT * FROM USER1 WHERE name ='Steve'")
# result = my_cursor.fetchall()
# for row in result:
#     print(row)

#where like and wildcards and or 

my_cursor.execute("SELECT * FROM USER1 WHERE NAME LIKE '%i%' OR AGE = 30 AND user_id=1")
result = my_cursor.fetchall()
for row in result:
    print(row)
    print(row[0])

#updating records
my_sql ="UPDATE user1 SET age =35 WHERE name ='Steve'"
my_cursor.execute(my_sql)
mydb.commit()

# my_cursor.execute("SELECT * FROM USER1 LIMIT 3")
# result = my_cursor.fetchall()
# for row in result:
#     print(row)

#offset1 means leave first one
# my_cursor.execute("SELECT * FROM USER1 LIMIT 2 OFFSET 1")
# result =my_cursor.fetchall()
# for row in result:
#     print(row)

#asc order
# my_cursor.execute("select * from user1 order by name ASC")
# result = my_cursor.fetchall()
# print("ASSENDING ORDER")
# for row in result:
#     print(row)

#Descending orders

my_cursor.execute("select * from user1 order by name DESC")
result = my_cursor.fetchall()
print("DESENDING ORDER")
for row in result:
    print(row)

#Delete records
my_sql ="DELETE FROM USER1 WHERE USER_ID =3"
my_cursor.execute(my_sql)
mydb.commit()


#create Databse
# my_cursor.execute("CREATE DATABASE testdb")

#create table with name of Customer
# my_cursor.execute("CREATE TABLE Customer(name VARCHAR(255), city VARCHAR(50) , email VARCHAR(255), age INT(10), Customer_id  INTEGER AUTO_INCREMENT PRIMARY KEY)")
# my_cursor.execute("SHOW TABLES")
# for table in my_cursor:
#     print(table[0])

#insert for multiple Records into customer table
# sqlStuff ="INSERT INTO customer (name,city, email, age, customer_id) VALUES (%s, %s, %s, %s, %s)"
# records =[
#     ("Tim", "Dublin", "tim@tim.com", 32 , 1),
#     ("Mary", "London", "mary@maary.com", 23, 2),
#     ("Steve", "Cork", "Steve@st.com", 12, 3)
# ]
# my_cursor.executemany(sqlStuff, records)
# mydb.commit()

#create table with name of Order 
# my_cursor.execute("CREATE TABLE Orders(Order_id INT Primary key, Customer_id INT NOT NULL, order_date Date, amount DECIMAL(10, 2), FOREIGN KEY(customer_id) REFERENCES Customer(Customer_id))")
# my_cursor.execute("SHOW TABLES")
# for table in my_cursor:
#     print(table[0])


#insert for multiple Records into Order table
# sqlStuff ="INSERT INTO Orders(order_id, customer_id, order_date, amount) VALUES (%s, %s, %s, %s)"
# records =[
#     (101, 1, '2026-12-1', 50.0),
#     (102, 2, '2026-12-2', 60.0),
#     (103, 3, '2026-12-3', 30.0),
# ]
# my_cursor.executemany(sqlStuff, records)
# mydb.commit()


#Join the tables
# sql = """
# SELECT c.name, o.order_id, o.order_date, o.amount
# FROM Customer AS c
# JOIN Orders AS o
# ON c.customer_id = o.customer_id
# ORDER BY o.order_date ASC
# """

# my_cursor.execute(sql)

# result = my_cursor.fetchall()

# for row in result:
#     print(row)

SQL_INNERJOIN ="""
SELECT c.name, o.amount FROM Customer c INNER JOIN Orders o on c.customer_id = o.customer_id;
"""
my_cursor.execute(SQL_INNERJOIN)
result = my_cursor.fetchall()
print("Total records:", len(result))
for row in result:
    print(row)



# SQL_LEFTJOIN = """
# SELECT c.name, o.amount
# FROM Customer c
# LEFT JOIN Orders o
# ON c.customer_id = o.customer_id;
# """

# my_cursor.execute(SQL_LEFTJOIN)

# result = my_cursor.fetchall()

# for row in result:
#     print("left join", row)



# # RIGHT JOIN

# SQL_RIGHTJOIN = """
# SELECT
#     c.name,
#     c.city,
#     o.order_id,
#     o.amount
# FROM Customer AS c
# RIGHT JOIN Orders AS o
# ON c.customer_id = o.customer_id;
# """

# my_cursor.execute(SQL_RIGHTJOIN)

# result = my_cursor.fetchall()

# print("Name\t   CITY\t   OrderNO\tAmount")
# print("----\t   ----\t   -----\t------")

# for row in result:
#     print(row)


# SQL ="""SELECT c.name, o.order_id,o.amount
# FROM Customer c
# RIGHT JOIN Orders o
# ON c.customer_id =o.customer_id
# ORDER BY o.amount DESC"""
# my_cursor.execute(SQL)
# result = my_cursor.fetchall()
# for row in result:
#     print(row)


# sql = """
# UPDATE Customer
# SET city = %s
# WHERE customer_id = %s
# """

# my_cursor.execute(sql, ("Limrick", 3))
# mydb.commit()

# sql="""SELECT *
# FROM Orders
# WHERE amount > (
#     SELECT AVG(amount)
#     FROM Orders
# );"""
# my_cursor.execute(sql)

# result = my_cursor.fetchall()
# print('Avg')
# for row in result:
#     print(row)


# my_cursor.execute("SELECT * FROM Customer")

# result = my_cursor.fetchall()

# for row in result:
#     print(row)

# Now execute another query
# my_cursor.execute("SELECT * FROM Orders")

# result = my_cursor.fetchall()

# for row in result:
#     print(row)

sql = """
SELECT DISTINCT city
FROM Customer;
"""

my_cursor.execute(sql)
result = my_cursor.fetchall()

for row in result:
    print(row)