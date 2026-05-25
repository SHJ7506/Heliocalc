from flask import Flask, render_template, request, redirect, url_for, session
import database   # Your DBMS logic file
import algorithms # Your DS logic file

app = Flask(__name__)
app.secret_key = 'heliocalc_secure_key_2026'

# ==========================================
# 1. CORE AUTHENTICATION (DBMS Connection)
# ==========================================

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        # You need these 4 lines to "catch" the data from your FSD-1 form
        fname = request.form.get('first_name')
        lname = request.form.get('last_name')
        email = request.form.get('email')
        password = request.form.get('password')
        
        # Save to DB
        database.register_user(f"{fname} {lname}", email, password)
        
        # Auto-login logic
        user = database.check_login(email, password)
        if user:
            session['user_id'] = user['user_id']
            session['user_name'] = user['full_name']
            return redirect(url_for('home')) 
            
    return render_template('signup.html')

# ==========================================
# 2. LOGIN (For Returning Users Only)
# ==========================================

# In your login route in app.py
# To this:
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # Your logic to handle the login form submission goes here
        return redirect(url_for('index'))
    return render_template('login.html')

# ==========================================
# 2. MAIN DASHBOARD (DS Connection)
# ==========================================

@app.route('/')
def home():
    # Renders your main landing page with the Graph button
    return render_template('home.html')
# ==========================================
# 3. STATIC PAGES (Confirmed 10 Routes)
# ==========================================

@app.route('/about')
def about(): 
    return render_template('about.html')

@app.route('/residential')
def residential(): 
    return render_template('residential.html')

@app.route('/commercial')
def commercial(): 
    return render_template('commercial.html')

@app.route('/industrial')
def industrial(): 
    return render_template('industrial.html')

@app.route('/team')
def team(): 
    return render_template('team.html')

@app.route('/faq')
def faq(): 
    return render_template('faq.html')

@app.route('/warranty')
def warranty(): 
    return render_template('warranty.html')

@app.route('/contact')
def contact(): 
    # Points to your contact-support.html file
    return render_template('contact-support.html')

@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/index')
def index():
    # This refers to the data entry page when Graph is clicked
    return render_template('index.html')

 # Add this at the top of routes.py

@app.route('/generate', methods=['POST'])
def generate_graph():
    # 1. Get data from the index.html input field named 'solar_data'
    data_from_index = request.form.get('solar_data') 
    
    # 2. DEFINE THE STATS VARIABLE
    stats = {'value': data_from_index, 'status': 'Processed'}
    
    # 3. Now this line will work!
    return render_template('result.html', stats=stats)
# ==========================================
# SOLAR SELLING PAGE (Free Quote)
# ==========================================

@app.route('/free-quote', methods=['GET', 'POST'])
def free_quote():
    if request.method == 'POST':
        # Retrieve data using the 'name' attributes from your HTML form
        full_name = request.form.get('full_name')  # Match the name="full_name" in HTML
        email = request.form.get('email')
        phone = request.form.get('phone')
        service_type = request.form.get('service_type')
        message = request.form.get('message')

        # Logic for processing (e.g., saving to a database or sending an email)
        # For now, we will just simulate success
        print(f"New Quote Request: {full_name}, {email}, {service_type}")

        # Provide feedback to the user
        flash('Thank you! Your quote request has been submitted successfully.', 'success')
        
        # Redirect back to home or a thank you page
        return redirect(url_for('home'))

    # If the method is GET, just show the home page (where the form is located)
    return render_template('home.html')

@app.route('/buy-solar', methods=['GET', 'POST'])
def buy_solar():

    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        package = request.form.get('package')

        # Set price based on package
        if package == "5kW":
            price = 300000
        elif package == "10kW":
            price = 550000
        elif package == "15kW":
            price = 800000
        else:
            price = 0

        database.save_order(name, email, phone, package, price)

        return render_template("order-success.html")

    return render_template("buy.html")

# ==========================================
# RUN SERVER
# ==========================================
if __name__ == '__main__':
    app.run(debug=True)