import psycopg2 

# connect to an existing database
conn = psycopg2.connect(
    database = "exampledb",
    user ="docker",
    password = "docker",
    host = "localhost"
    #host = "0.0.0.0" doesn't work on window
)

#open cursor to perform a database operations
cur = conn.cursor()
#insert data into the table
cur.execute("INSERT INTO student (name, age) VALUES(%s, %s)", ("malu", 22))
#Query the database
cur.execute("SELECT * FROM student")
rows = cur.fetchall()

if not len(rows):
    print("No data found")
else:
    for row in rows:
        print(row)
    

    
#close the communication with the database
cur.close()
conn.close()