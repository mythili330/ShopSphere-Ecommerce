from flask import Flask, render_template, request, redirect, session
from flask_mysqldb import MySQL

app = Flask(__name__)

# SECRET KEY

app.secret_key = 'shopsphere_secret'

# MYSQL CONFIGURATION

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'ecommerce_store'

mysql = MySQL(app)

# =========================
# HOME PAGE
# =========================

@app.route('/')

def home():

    return render_template('index.html')


# =========================
# REGISTER PAGE
# =========================

@app.route('/register', methods=['GET', 'POST'])

def register():

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        cur = mysql.connection.cursor()

        cur.execute(
            "INSERT INTO users(name,email,password) VALUES(%s,%s,%s)",
            (name, email, password)
        )

        mysql.connection.commit()

        cur.close()

        # SESSION START

        session['user'] = name

        return redirect('/dashboard')

    return render_template('register.html')

# =========================
# PRODUCTS PAGE
# =========================

@app.route('/products')

def products():

    if 'user' in session:

        return render_template(
            'products.html',
            user=session['user']
        )

    return redirect('/login')


# =========================
# LOGIN PAGE
# =========================

@app.route('/login', methods=['GET', 'POST'])

def login():

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        cur = mysql.connection.cursor()

        cur.execute(
            "SELECT * FROM users WHERE email=%s AND password=%s",
            (email, password)
        )

        user = cur.fetchone()

        cur.close()

        if user:

            # STORE USER SESSION

            session['user'] = user[1]

            return redirect('/dashboard')

        else:

            return "Invalid Email or Password"

    return render_template('login.html')

# =========================
# CART PAGE
# =========================

@app.route('/cart')

def cart():

    if 'user' in session:

        return render_template(
            'cart.html',
            user=session['user']
        )

    return redirect('/login')

# =========================
# DASHBOARD PAGE
# =========================

@app.route('/dashboard')

def dashboard():

    # CHECK IF USER LOGGED IN

    if 'user' in session:

        return render_template(
            'dashboard.html',
            user=session['user']
        )

    return redirect('/login')

# CHECKOUT PAGE

@app.route('/checkout')
def checkout():

    if 'user' in session:

        return render_template(
            'checkout.html',
            user=session['user']
        )

    return redirect('/login')


# PAYMENT PAGE

@app.route('/payment')
def payment():

    if 'user' in session:

        return render_template(
            'payment.html',
            user=session['user']
        )

    return redirect('/login')


# ORDER SUCCESS PAGE

@app.route('/success')
def success():

    if 'user' in session:

        return render_template(
            'success.html',
            user=session['user']
        )

    return redirect('/login')

# =========================
# LOGOUT
# =========================

@app.route('/logout')

def logout():

    session.pop('user', None)

    return redirect('/')


# =========================
# RUN APP
# =========================

if __name__ == '__main__':

    app.run(debug=True)