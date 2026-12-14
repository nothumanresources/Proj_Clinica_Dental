from flask import Flask, render_template, request
from SQLCon import f_addAtencion,f_addCita,f_addEquip,f_addMotivo,f_addOpinion,f_addReporte,f_checkusermail,f_checkusernum,f_newConsultorio,f_newDentist,f_newPatient

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("index.html")

@app.route("/signup")
def nuevasesion():
    return render_template("signup.html")

@app.route("/login")
def cargarsesion():
    return render_template("login.html")

@app.route("/trylogin",methods=["POST"])
def revisar_Usuario():
    userid=request.form["numocel"]
    passkey=request.form["passkey"]
    if '@' in userid:
        isuser=f_checkusermail(userid)
        if(isuser[0]):
            session=isuser[1]
            return render_template("index.html") #readd ,session=session into parenthesis, removed for testing
    else:
        return render_template("login.html")

if __name__ == "__main__":

    app.run(debug=True)