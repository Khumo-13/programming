from flask import Flask, render_template, request, redirect,session
import mysql.connector
import matplotlib.pyplot as plt
import pandas as pd

db=mysql.connector.connect(
    host="localhost",
    user="root",
    port="330",
    password="Khumo04/=",
    database="apple",
)

cursor=db.cursor()

app= Flask(__name__)
app.secret_key="secretkey123"

@app.route("/")
def Home():
    return render_template("index.html")

@app.route("/register.html", methods=["GET","POST"])
def Register():
    if request.method=="POST":
        username=request.form["username"]
        password=request.form["password"]
        query="INSERT INTO user_info(username,password)VALUES(%s,%s)"
        values=(username,password)
        cursor.execute(query,values)
        db.commit()
        return redirect("login.html")
    return render_template("register.html")

@app.route("/login.html",methods=["GET","POST"])
def Login():
    if request.method=="POST":
        username=request.form["username"]
        password=request.form["password"]
        query="SELECT*FROM user_info WHERE username=%s AND password=%s"
        values=(username,password)
        cursor.execute(query,values)
        user=cursor.fetchone()
        if user:
            return redirect("dashboard.html")
        else:
            return "Invalid credentials"
    return render_template("login.html")

@app.route("/dashboard.html")
def dashboard():
    return render_template("dashboard.html")

@app.route("/graph.html")
def graph():
    df=pd.read_csv("Apple_data.csv")
    df["Product_Year"]=df["Product_Year".str.split().str[1]]
    df["Product_Year"] = pd.to_numeric(df["Product_Year"], errors='coerce')
    df["Purchase_Year"] = pd.to_numeric(df["Purchase_Year"], errors='coerce')
    df.plot(x="Purchase_Year",y="Product_Year",kind="line")

    plt.xlabel="Purchase_Year",
    plt.ylabel="Product_Year",
    plt.title="Purchase_Year vs Product_Year",
    graph_path="static","graph.png"
    plt.savefig(graph_path)
    plt.close()
    return render_template("graph.html")

if __name__=="__main__":
    app.run(debug=True)