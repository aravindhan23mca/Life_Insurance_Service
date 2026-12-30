from flask import Flask, render_template, request , redirect , url_for
import mysql.connector

app = Flask(__name__)

@app.route('/')
def home():
    return render_template("home.html")

@app.route('/plan_select.html')
def plan_select():
    return render_template("plan_select.html")

@app.route('/about.html')
def about():
    return render_template("about.html")

@app.route('/admin',methods=['GET','POST'])
@app.route('/admin.html',methods=['GET','POST'])
def admin():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        conn = mysql.connector.connect(
            host="localhost",
            user = "root",
            password = "root",
            database = "LIC_DB"
        )
        
        cursor = conn.cursor()
        
        
        cursor.execute("select * from admin_login1 where username=%s and password=%s",(username,password))
        user = cursor.fetchone()
        if user:
            return redirect(url_for('users_update'))
        else:
            return """
                   <h2>Invalid Users</h2>
                   <a href="/admin">Login Again</a>
                   """
    return render_template('admin.html')               

@app.route('/register', methods=['GET', 'POST'])
#@app.route('/register.html',metthod=['GET','PPST'])
def register():

    if request.method == 'POST':

        name = request.form['name']
        dob = request.form['dob']
        gender = request.form['gender']
        email = request.form['email']
        mobile = request.form['mobile']
        address = request.form['address']
        occupation = request.form['occupation']
        income = request.form['income']
        policy = request.form['policy']
        sum_assured = request.form['sum_assured']
        payment_mode = request.form['payment_mode']
        message = request.form['message']

        Conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root",
            database="LIC_DB"
        )

        cursor = Conn.cursor()

        # INSERT QUERY
        sql = """INSERT INTO customer
        (name, dob, gender, email, mobile, address,
        occupation, income, policy, sum_assured,
        payment_mode, message)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"""

        values = (
            name, dob, gender, email, mobile, address,
            occupation, income, policy, sum_assured,
            payment_mode, message
        )

        cursor.execute(sql, values)

        Conn.commit()

        cursor.close()
        Conn.close()

        return """
        <h2>Record Inserted Successfully!</h2>
        <a href="/register">Register Another Customer</a>
        """

    return render_template('register.html')

@app.route('/delete/<int:id>')
def delete(id):

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="LIC_DB"
    )

    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM customer WHERE id=%s", (id,)
    )

    conn.commit()

    cursor.close()
    conn.close()

    return redirect(url_for('users_update'))

@app.route('/users_update')
def users_update():
    if request.method == 'GET':
        conn = mysql.connector.connect(
            host = "localhost",
            user = "root",
            password = "root",
            database = "LIC_DB"
        )    
        
        cursor = conn.cursor()
        cursor.execute("select * from customer")
        data = cursor.fetchall()
        cursor.close()
        conn.close()
        
        return render_template("users_update.html",data=data)
    
    

if __name__ == "__main__":
    app.run(debug=True)