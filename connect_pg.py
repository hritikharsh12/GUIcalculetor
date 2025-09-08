import psycopg2
conn = psycopg2.connect(host="localhost", dbname ="bank",user = "postgres" , password="@hritik174",port ="5432")
cur = conn.cursor()
cur.execute

conn.commit()
cur.close()
conn.close()