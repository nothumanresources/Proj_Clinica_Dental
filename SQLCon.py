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
    valores=(curp,nombre,apellidoP,apellidoM,uid)
    cursor.execute(sql,valores)
    newcon.commit()
    cursor.close()
    newcon.close()

def f_newConsultorio():
    newcon=f_conRemote()
    cursor=newcon.cursor()
    sql="""INSERT INTO consultorios(NumConsultorio) VALUES(NULL)"""
    cursor.execute(sql)
    newcon.commit()
    cursor.close()
    newcon.close()

def f_addMotivo(motive):
    newcon=f_conRemote()
    cursor=newcon.cursor()
    sql="""INSERT INTO motivos(idMotivo,Motivo) VALUES(NULL,%s)"""
    valores=(motive)
    cursor.execute(sql,valores)
    newcon.commit()
    cursor.close()
    newcon.close()

def f_addEquip(numConsultorio,idMotivo):
    newcon=f_conRemote()
    cursor=newcon.cursor()
    sql="""INSERT INTO equipamiento(idEqCon,numConsultorio,idMotivo) VALUES(NULL,%s,%s)"""
    valores=(numConsultorio,idMotivo)
    cursor.execute(sql,valores)
    newcon.commit()
    cursor.close()
    newcon.close()

def f_addCita(fechaHora,curp,cedula,numConsultorio,idMotivo):
    newcon=f_conRemote()
    cursor=newcon.cursor()
    sql="""INSERT INTO Citas(fechaHora,Curp,Cedula,numConsultorio,idMotivo) VALUES (%s,%s,%s,%s,%s)"""
    valores=(fechaHora,curp,cedula,numConsultorio,idMotivo)
    cursor.execute(sql,valores)
    newcon.commit()
    cursor.close()
    newcon.close()

def f_addAtencion(idCita,diagnostico,tratamiento):
    newcon=f_conRemote()
    cursor=newcon.cursor()
    sql="""INSERT INTO Atencion(idCita,diagnostico,tratamiento) VALUES (%s,%s,%s)"""
    valores=(idCita,diagnostico,tratamiento)
    cursor.execute(sql,valores)
    newcon.commit()
    cursor.close()
    newcon.close()

def f_addOpinion(idAtencion,curp,cedula,satisfaccion):
    newcon=f_conRemote()
    cursor=newcon.cursor()
    sql="""INSERT INTO opinion(idAtencion,Curp,Cedula,Satisfaccion) VALUES (%s,%s,%s,%s)"""
    valores=(idAtencion,curp,cedula,satisfaccion)
    cursor.execute(sql,valores)
    newcon.commit()
    cursor.close()
    newcon.close()

def f_addReporte(idOpinion,notas):
    newcon=f_conRemote()
    cursor=newcon.cursor()
    sql="""INSERT INTO reportes(idOpinion,peticion) VALUES (%s,%s)"""
    valores=(idOpinion,notas)
    cursor.execute(sql,valores)
    newcon.commit()
    cursor.close()
    newcon.close()

def f_checkusermail(email):
    newcon=f_conRemote()
    cursor=newcon.cursor()
    sql="""SELECT idUsuario,Email FROM usuarios WHERE Email=%s"""
    values=(email)
    cursor.execute(sql,values)
    if len(cursor.fetchone[1])==0:
        cursor.close()
        newcon.close()
        return False
    else:
        uid=cursor.fetchone[0]
        sql="""SELECT Nombre FROM pacientes WHERE idUsuario=%s"""
        values(uid)
        cursor.execute(sql,values)
        nombre=cursor.fetchone[0]
        cursor.close()
        newcon.close()
        return [True,nombre]
    


def f_checkusernum(cell):
    newcon=f_conRemote()
    cursor=newcon.cursor()
    sql="""SELECT idUsuario,NumeroTelefono FROM usuarios WHERE NumeroTelefono=%s"""
    values=(cell)
    cursor.execute(sql,values)
    if len(cursor.fetchone[1])==0:
        cursor.close()
        newcon.close()
        return False
    else:
        uid=cursor.fetchone[0]
        sql="""SELECT Nombre FROM pacientes WHERE idUsuario=%s"""
        values(uid)
        cursor.execute(sql,values)
        nombre=cursor.fetchone[0]
        cursor.close()
        newcon.close()
        return [True,nombre]