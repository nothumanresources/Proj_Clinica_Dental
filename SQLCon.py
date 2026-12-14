import os
import mysql.connector

from dotenv import load_dotenv

load_dotenv()

def f_con():
    con=mysql.connector.connect(
        host=os.getenv("DB_LOCAL_HOST"),
        user=os.getenv("DB_LOCAL_USER"),
        password=os.getenv("DB_LOCAL_PASSWORD"),
        database=os.getenv("DB_LOCAL_NAME")
    )
    return con

def f_conRemote():
    con=mysql.connector.connect(
        host=os.getenv("DB_AIVEN_HOST"),
        post=int(os.getenv("DB_AIVEN_PORT")),
        database=os.getenv("DB_AIVEN_NAME"),
        user=os.getenv("DB_AIVEN_USER"),
        password=os.getenv("DB_AIVEN_PASSWORD"),
        sslmode="require",
        options="-c client_encoding=UTF8"
    )
    return con

def f_newDentist(cedula, nombre, apellidoP, apellidoM, email, numTel, contrasena):
    newcon=f_conRemote()
    cursor=newcon.cursor()
    sql="""INSERT INTO usuarios(Email,NumeroTelefono,Contrasena) VALUES (%s,%s,%s)"""
    valores=(email,numTel,contrasena)
    cursor.execute(sql,valores)
    newcon.commit()
    sql="""SELECT idUsuario FROM usuarios WHERE email=%s"""
    valores=(email)
    cursor.execute(sql,valores)
    uid=cursor.fetchone()[0]
    sql="""INSERT INTO dentistas(Cedula,Nombre,ApellidoP,ApellidoM,idUsuario) VALUES (%s,%s,%s,%s,%s)"""
    valores=(cedula,nombre,apellidoP,apellidoM,uid)
    cursor.execute(sql,valores)
    newcon.commit()
    cursor.close()
    newcon.close()

def f_newPatient(curp,nombre,apellidoP,apellidoM,email,numTel,contrasena):
    newcon=f_conRemote()
    cursor=newcon.cursor()
    sql="""INSERT INTO usuarios(Email,NumroTelefono,Contrasena) VALUES (%s,%s,%s)"""
    valores=(email,numTel,contrasena)
    cursor.execute(sql,valores)
    newcon.commit()
    sql="""SELECT idUsuario FROM usuarios WHERE email=%s"""
    valores=(email)
    cursor.execute(sql,valores)
    uid=cursor.fetchone()[0]
    sql="""INSERT INTO pacientes(Curp,Nombre,ApellidoP,ApellidoM,idUsuario) VALUES(%s,%s,%s,%s,%s)"""
    cursor.execute(sql,valores)
    newcon.commit()
    cursor.close()
    newcon.close()