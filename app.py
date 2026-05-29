from flask import Flask, render_template, request, redirect
import sqlite3

# ✅ APP DEFINE (MOST IMPORTANT)
app = Flask(__name__)

# ✅ DATABASE CREATE (safe - bar bar run ho sakta hai)
conn = sqlite3.connect('database.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS patients (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    glucose REAL,
    hb REAL,
    cholesterol REAL,
    remarks TEXT
)
''')

conn.commit()
conn.close()

# ✅ HOME PAGE
@app.route('/')
def index():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM patients")
    data = cursor.fetchall()
    conn.close()
    return render_template('index.html', patients=data)

# ✅ ADD PATIENT
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        glucose = request.form['glucose']
        hb = request.form['hb']
        cholesterol = request.form['cholesterol']

        # simple prediction
        if float(glucose) > 7 or float(cholesterol) > 6:
            remarks = "High Risk"
        elif float(hb) < 12:
            remarks = "Medium Risk"
        else:
            remarks = "Healthy"

        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO patients (name, email, glucose, hb, cholesterol, remarks)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (name, email, glucose, hb, cholesterol, remarks))

        conn.commit()
        conn.close()
        return redirect('/')

    return render_template('add.html')

# ✅ DELETE
@app.route('/delete/<int:id>')
def delete(id):
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute("DELETE FROM patients WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect('/')

# ✅ RUN APP
if __name__ == '__main__':
    app.run(debug=True)