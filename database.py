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
my_cursor.execute("select * from user1 order by name ASC")
result = my_cursor.fetchall()
print("ASSENDING ORDER")
for row in result:
    print(row)


my_cursor.execute("select * from user1 order by name DESC")
result = my_cursor.fetchall()
print("DESENDING ORDER")
for row in result:
    print(row)

