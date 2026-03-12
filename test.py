import pymysql

conexion = pymysql.connect(
    host='localhost', 
    user='root', 
    password='megalos1.', 
    database='restaurante',
    port=3306      
)

try:
    
    cursor = conexion.cursor()
    
    consulta = "SELECT * FROM platillos;" 

    cursor.execute(consulta)

    resultados = cursor.fetchall() 

    for fila in resultados:
        print(fila)

finally:
    conexion.close()