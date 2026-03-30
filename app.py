from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Iphone12345",
    database="kumar"
)

cursor = db.cursor()

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        cursor.execute(
            "INSERT INTO data VALUES (%s,%s,%s,%s,%s)",
            (
                request.form['name'],
                request.form['mobilenumber'],
                request.form['money'],
                request.form['data'],
                request.form['interstpay']
            )
        )
        db.commit()
        return "Inserted ✅"

    return render_template("index.html")

app.run(debug=True)