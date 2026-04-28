import sqlite3
conn = sqlite3.connect("eventos.db")
cursor= conn.cursor()

nome= input("Nome:")
tipo= input("Tipo:")
data= input("data:")
descrição=input("descrição:")
 


cursor.execute("INSERT INTO eventos (nome, tipo, data, descrição) VALUES (?, ?, ?, ?)")