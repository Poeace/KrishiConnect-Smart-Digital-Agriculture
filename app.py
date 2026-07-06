"""
Krishiconnect - Smart Digital Agriculture Support System
Main Flask Application
"""

from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3
import hashlib
import csv
from functools import wraps
from datetime import datetime
import random
import string

app = Flask(__name__)
app.secret_key = 'krishiconnect_secret_key_2024'

# Database initialization
def init_db():
    conn = sqlite3.connect('database.db')
    c = conn.cursor()
    
    # Users table (farmers)
    c.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        phone TEXT,
        address TEXT,
        farm_size TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    
    # Admins table
    c.execute('''CREATE TABLE IF NOT EXISTS admins (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        secret_key TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    
    # Crop data table
    c.execute('''CREATE TABLE IF NOT EXISTS crops (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        crop_name TEXT NOT NULL,
        season TEXT,
        fertilizer_recommendations TEXT,
        irrigation_schedule TEXT,
        pest_alerts TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    
    # Market data table
    c.execute('''CREATE TABLE IF NOT EXISTS market_data (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        crop_name TEXT NOT NULL,
        price_per_quintal REAL,
        demand_level TEXT,
        supply_info TEXT,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    
    # Weather data table
    c.execute('''CREATE TABLE IF NOT EXISTS weather_data (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        region TEXT NOT NULL,
        temperature TEXT,
        humidity TEXT,
        rainfall TEXT,
        forecast TEXT,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    
    # Soil data table
    c.execute('''CREATE TABLE IF NOT EXISTS soil_data (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        region TEXT NOT NULL,
        ph_level TEXT,
        nitrogen_content TEXT,
        phosphorus_content TEXT,
        potassium_content TEXT,
        recommendations TEXT,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    
    # Buyers table
    c.execute('''CREATE TABLE IF NOT EXISTS buyers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        phone TEXT,
        address TEXT,
        business_type TEXT,
        crop_preferences TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')

    
    # Insert default admin if not exists
    c.execute("SELECT * FROM admins WHERE email = ?", ('admin@krishiconnect.com',))
    if not c.fetchone():
        # Default admin: email: admin@krishiconnect.com, password: admin123, secret: KRISHI2024
        admin_password = hashlib.sha256('admin123'.encode()).hexdigest()
        c.execute("INSERT INTO admins (email, password, secret_key) VALUES (?, ?, ?)",
                  ('admin@krishiconnect.com', admin_password, 'KRISHI2024'))
    
    # Insert sample crop data
    c.execute("SELECT COUNT(*) FROM crops")
    if c.fetchone()[0] == 0:
        sample_crops = [
            ('Rice', 'Kharif', 'Use NPK fertilizer (100:50:50 kg/ha). Apply urea in split doses.', 
             'Maintain 5-10cm water depth. Irrigate every 2-3 days in summer.', 
             'Watch for brown planthopper and bacterial leaf blight.'),
            ('Wheat', 'Rabi', 'Apply 120:60:40 kg NPK/ha. Use zinc sulfate if deficient.',
             'Critical irrigation at crown root initiation and grain filling stage.',
             'Monitor for rust diseases and aphid attack.'),
            ('Cotton', 'Kharif', 'Apply 100:50:50 kg NPK/ha. Boron application important.',
             'Critical irrigation at flowering and boll development stage.',
             'Watch for bollworm and pink bollworm.'),
            ('Maize', 'Kharif', 'Apply 120:60:40 kg NPK/ha. Side dressing recommended.',
             'Maintain adequate moisture especially at tasseling stage.',
             'Fall armyworm and stalk borer are major pests.'),
            ('Sugarcane', 'Annual', 'Apply 250:60:60 kg NPK/ha. Varies by variety.',
             'Frequent irrigation at 7-10 days interval. Avoid water stagnation.',
             'Early shoot borer and red rot need attention.')
        ]
        c.executemany("INSERT INTO crops (crop_name, season, fertilizer_recommendations, irrigation_schedule, pest_alerts) VALUES (?, ?, ?, ?, ?)",
                      sample_crops)
    
    # Insert sample market data
    c.execute("SELECT COUNT(*) FROM market_data")
    if c.fetchone()[0] == 0:
        sample_market = [
            ('Rice', 2100, 'High', 'Sufficient supply from Punjab and Haryana'),
            ('Wheat', 2275, 'High', 'Good stock from Madhya Pradesh and Uttar Pradesh'),
            ('Cotton', 6620, 'Medium', 'Gujarat and Maharashtra are major suppliers'),
            ('Maize', 1962, 'Medium', 'Demand up due to poultry feed industry'),
            ('Sugarcane', 3500, 'High', 'Sugar mills procurement is steady')
        ]
        c.executemany("INSERT INTO market_data (crop_name, price_per_quintal, demand_level, supply_info) VALUES (?, ?, ?, ?)",
                      sample_market)
    
    # Insert sample weather data
    c.execute("SELECT COUNT(*) FROM weather_data")
    if c.fetchone()[0] == 0:
        sample_weather = [
            ('North India', '25-35°C', '60-70%', 'Monsoon rains expected', 'Favorable for kharif crops'),
            ('South India', '28-38°C', '70-80%', 'Heavy rainfall warning', 'Avoid field operations'),
            ('East India', '26-34°C', '75-85%', 'Moderate rainfall', 'Ideal for rice cultivation'),
            ('West India', '28-40°C', '50-60%', 'Low humidity', 'Ensure irrigation')
        ]
        c.executemany("INSERT INTO weather_data (region, temperature, humidity, rainfall, forecast) VALUES (?, ?, ?, ?, ?)",
                      sample_weather)
    
    # Insert sample soil data
    c.execute("SELECT COUNT(*) FROM soil_data")
    if c.fetchone()[0] == 0:
        sample_soil = [
            ('North India', '6.5-7.5', 'Medium', 'High', 'Medium', 'Suitable for wheat and rice'),
            ('South India', '5.5-6.5', 'Low', 'Medium', 'Low', 'Apply lime and organic matter'),
            ('East India', '5.0-6.0', 'High', 'Medium', 'Medium', 'Good for rice cultivation'),
            ('West India', '7.0-8.5', 'Low', 'High', 'High', 'Use drip irrigation')
        ]
        c.executemany("INSERT INTO soil_data (region, ph_level, nitrogen_content, phosphorus_content, potassium_content, recommendations) VALUES (?, ?, ?, ?, ?, ?)",
                      sample_soil)
    
    conn.commit()
    conn.close()

# Initialize database on startup
init_db()

# Helper functions
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def get_db_connection():
    conn = sqlite3.connect('database.db', timeout=10.0, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session and 'admin_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'admin_id' not in session:
            flash('Admin access required!', 'error')
            return redirect(url_for('admin_login'))
        return f(*args, **kwargs)
    return decorated_function

def import_soil_from_csv():
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('DELETE FROM soil_data')
    with open('data.csv', 'r') as f:
        reader = csv.DictReader(f)
        ph_map = {
            'Laterite Soil': '5.5-6.5', 'Lateritic Soil': '5.5-6.5', 
            'Red Soil': '6.0-7.0', 'Red Loamy Soil': '6.0-7.0', 'Red Sandy Soil': '6.5-7.5',
            'Black Soil': '7.5-8.5', 'Black Cotton Soil': '8.0-8.5', 'Deep Black Soil': '8.0-8.5', 
            'Alluvial Soil': '6.5-7.5'
        }
        for row in reader:
            region = row['Place_Name']
            soil_name = row['Soil_Name']
            ph_level = ph_map.get(soil_name, '6.0-7.5')
            n = p = k = 'Medium'
            rec = f"soil_type: {soil_name}, suitable_crops: {row['Crops_Grown']}"
            c.execute("""INSERT INTO soil_data (region, ph_level, nitrogen_content, phosphorus_content, potassium_content, recommendations, updated_at) VALUES (?, ?, ?, ?, ?, ?, CURRENT_TIMESTAMP)""", (region, ph_level, n, p, k, rec))
    conn.commit()
    conn.close()

def load_buyer_csv():
    """Load buyer_data.csv into structured crop listings data"""
    buyer_crops = []
    try:
        with open('buyer_data.csv', 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                buyer_crops.append({
                    'crop_name': row['Crop'].strip(),
                    'price_per_quintal': row['Current Price (₹/Quintal)'].strip(),
                    'demand_level': row['Availability Level'].strip(),
                    'supply_info': row['Area (Region Name)'].strip()
                })
    except FileNotFoundError:
        buyer_crops = []
    return buyer_crops

# Routes

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        # Generate CAPTCHA
        captcha = ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))
        session['captcha'] = captcha
        return render_template('login.html', captcha_text=captcha)
    
    if request.method == 'POST':
        if 'captcha' not in session or request.form['captcha'].upper().strip() != session['captcha']:
            flash('Invalid CAPTCHA!', 'error')
            # Regenerate CAPTCHA
            captcha = ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))
            session['captcha'] = captcha
            return render_template('login.html', captcha_text=captcha)
        
        del session['captcha']  # Clear after use
        
        email = request.form['email']
        password = hash_password(request.form['password'])
        
        conn = get_db_connection()
        # Check users (farmers)
        user = conn.execute('SELECT * FROM users WHERE email = ? AND password = ?', (email, password)).fetchone()
        if user:
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['user_type'] = 'farmer'
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        
        # Check buyers
        buyer = conn.execute('SELECT * FROM buyers WHERE email = ? AND password = ?', (email, password)).fetchone()
        if buyer:
            session['buyer_id'] = buyer['id']
            session['username'] = buyer['username']
            session['user_type'] = 'buyer'
            flash('Login successful!', 'success')
            return redirect(url_for('buyer_dashboard'))
        
        conn.close()
        flash('Invalid email or password!', 'error')
        # Regenerate CAPTCHA on failure
        captcha = ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))
        session['captcha'] = captcha
        return render_template('login.html', captcha_text=captcha)


@app.route('/register_type')
def register_type():
    return render_template('register_type.html')

@app.route('/register_farmer', methods=['GET', 'POST'])
def register_farmer():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = hash_password(request.form['password'])
        phone = request.form['phone']
        address = request.form['address']
        farm_size = request.form['farm_size']
        
        try:
            conn = get_db_connection()
            conn.execute('INSERT INTO users (username, email, password, phone, address, farm_size) VALUES (?, ?, ?, ?, ?, ?)',
                        (username, email, password, phone, address, farm_size))
            conn.commit()
            conn.close()
            flash('Farmer registration successful! Please login.', 'success')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError as e:
            flash(f'Registration failed: Email or username already exists. ({str(e)})', 'error')
        except Exception as e:
            flash(f'Registration error: {str(e)}', 'error')
    
    return render_template('farmer_register.html')

@app.route('/register_buyer', methods=['GET', 'POST'])
def register_buyer():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = hash_password(request.form['password'])
        phone = request.form['phone']
        address = request.form['address']
        business_type = request.form['business_type']
        crop_preferences = request.form.get('crop_preferences', '')
        
        try:
            conn = get_db_connection()
            conn.execute('INSERT INTO buyers (username, email, password, phone, address, business_type, crop_preferences) VALUES (?, ?, ?, ?, ?, ?, ?)',
                        (username, email, password, phone, address, business_type, crop_preferences))
            conn.commit()
            conn.close()
            flash('Buyer registration successful! Please login.', 'success')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError as e:
            flash(f'Registration failed: Email or username already exists. ({str(e)})', 'error')
        except Exception as e:
            flash(f'Registration error: {str(e)}', 'error')
    
    return render_template('buyer_register.html')

@app.route('/admin_login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'GET':
        # Generate CAPTCHA
        captcha = ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))
        session['captcha'] = captcha
        return render_template('admin_login.html', captcha_text=captcha)
    
    if request.method == 'POST':
        if 'captcha' not in session or request.form['captcha'].upper().strip() != session['captcha']:
            flash('Invalid CAPTCHA!', 'error')
            # Regenerate CAPTCHA
            captcha = ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))
            session['captcha'] = captcha
            return render_template('admin_login.html', captcha_text=captcha)
        
        del session['captcha']  # Clear after use
        
        email = request.form['email']
        password = hash_password(request.form['password'])
        secret_key = request.form['secret_key']
        
        conn = get_db_connection()
        admin = conn.execute('SELECT * FROM admins WHERE email = ? AND password = ? AND secret_key = ?',
                            (email, password, secret_key)).fetchone()
        conn.close()
        
        if admin:
            session['admin_id'] = admin['id']
            session['admin_email'] = admin['email']
            flash('Admin login successful!', 'success')
            return redirect(url_for('admin_dashboard'))
        else:
            flash('Invalid admin credentials or secret key!', 'error')
            # Regenerate CAPTCHA on failure
            captcha = ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))
            session['captcha'] = captcha
            return render_template('admin_login.html', captcha_text=captcha)

@app.route('/dashboard')
@login_required
def dashboard():
    if session.get('user_type') != 'farmer':
        flash('Access denied. Farmers only.', 'error')
        return redirect(url_for('login'))
    
    conn = get_db_connection()
    
    # Get user profile
    user = conn.execute('SELECT * FROM users WHERE id = ?', (session['user_id'],)).fetchone()
    
    # Get all data for dashboard
    crops = conn.execute('SELECT * FROM crops').fetchall()
    weather = conn.execute('SELECT * FROM weather_data').fetchall()
    soil = conn.execute('SELECT * FROM soil_data').fetchall()
    market = conn.execute('SELECT * FROM market_data').fetchall()
    
    conn.close()
    
    return render_template('dashboard.html', user=user, crops=crops, weather=weather, soil=soil, market=market)

@app.route('/buyer_dashboard')
def buyer_dashboard():
    if 'buyer_id' not in session:
        flash('Please login as buyer.', 'error')
        return redirect(url_for('login'))
    
    conn = get_db_connection()
    buyer = conn.execute('SELECT * FROM buyers WHERE id = ?', (session['buyer_id'],)).fetchone()
    crops = conn.execute('SELECT * FROM crops').fetchall()
    market = conn.execute('SELECT * FROM market_data').fetchall()
    conn.close()
    
    buyer_crops = load_buyer_csv()
    
    return render_template('buyer_dashboard.html', buyer=buyer, market_data=market, crops=crops, buyer_crops=buyer_crops)


@app.route('/admin_dashboard')
@admin_required
def admin_dashboard():
    conn = get_db_connection()
    
    # Get statistics
    total_users = conn.execute('SELECT COUNT(*) FROM users').fetchone()[0]
    total_crops = conn.execute('SELECT COUNT(*) FROM crops').fetchone()[0]
    total_market = conn.execute('SELECT COUNT(*) FROM market_data').fetchone()[0]
    total_weather = conn.execute('SELECT COUNT(*) FROM weather_data').fetchone()[0]
    total_soil = conn.execute('SELECT COUNT(*) FROM soil_data').fetchone()[0]
    
    # Get all data
    users = conn.execute('SELECT * FROM users').fetchall()
    crops = conn.execute('SELECT * FROM crops').fetchall()
    market = conn.execute('SELECT * FROM market_data').fetchall()
    weather = conn.execute('SELECT * FROM weather_data').fetchall()
    soil = conn.execute('SELECT * FROM soil_data').fetchall()
    
    conn.close()
    
    return render_template('admin_dashboard.html', 
                           total_users=total_users, total_crops=total_crops,
                           total_market=total_market, total_weather=total_weather,
                           total_soil=total_soil, users=users, crops=crops,
                           market=market, weather=weather, soil=soil)

@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out successfully!', 'success')
    return redirect(url_for('index'))

# Admin CRUD Operations
@app.route('/add_crop', methods=['POST'])
@admin_required
def add_crop():
    crop_name = request.form['crop_name']
    season = request.form['season']
    fertilizer = request.form['fertilizer']
    irrigation = request.form['irrigation']
    pest = request.form['pest']
    
    conn = get_db_connection()
    conn.execute('INSERT INTO crops (crop_name, season, fertilizer_recommendations, irrigation_schedule, pest_alerts) VALUES (?, ?, ?, ?, ?)',
                (crop_name, season, fertilizer, irrigation, pest))
    conn.commit()
    conn.close()
    
    flash('Crop added successfully!', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/add_market_data', methods=['POST'])
@admin_required
def add_market_data():
    crop_name = request.form['crop_name']
    price = request.form['price']
    demand = request.form['demand']
    supply = request.form['supply']
    
    conn = get_db_connection()
    conn.execute('INSERT INTO market_data (crop_name, price_per_quintal, demand_level, supply_info) VALUES (?, ?, ?, ?)',
                (crop_name, price, demand, supply))
    conn.commit()
    conn.close()
    
    flash('Market data added successfully!', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/add_weather_data', methods=['POST'])
@admin_required
def add_weather_data():
    region = request.form['region']
    temp = request.form['temperature']
    humidity = request.form['humidity']
    rainfall = request.form['rainfall']
    forecast = request.form['forecast']
    
    conn = get_db_connection()
    conn.execute('INSERT INTO weather_data (region, temperature, humidity, rainfall, forecast) VALUES (?, ?, ?, ?, ?)',
                (region, temp, humidity, rainfall, forecast))
    conn.commit()
    conn.close()
    
    flash('Weather data added successfully!', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/add_soil_data', methods=['POST'])
@admin_required
def add_soil_data():
    region = request.form['region']
    ph = request.form['ph_level']
    n = request.form['nitrogen']
    p = request.form['phosphorus']
    k = request.form['potassium']
    rec = request.form['recommendations']
    
    conn = get_db_connection()
    conn.execute('INSERT INTO soil_data (region, ph_level, nitrogen_content, phosphorus_content, potassium_content, recommendations) VALUES (?, ?, ?, ?, ?, ?)',
                (region, ph, n, p, k, rec))
    conn.commit()
    conn.close()
    
    flash('Soil data added successfully!', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/delete_user/<int:id>')
@admin_required
def delete_user(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM users WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    flash('User deleted successfully!', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/delete_crop/<int:id>')
@admin_required
def delete_crop(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM crops WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    flash('Crop deleted successfully!', 'success')
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/import_soil_csv', methods=['POST'])
@admin_required
def import_soil_csv():
    try:
        import_soil_from_csv()
        flash('Soil data imported from CSV successfully! Check soil section.', 'success')
    except Exception as e:
        flash(f'CSV import failed: {str(e)}', 'error')
    return redirect(url_for('admin_dashboard'))

@app.route('/update_profile', methods=['POST'])
@login_required
def update_profile():
    phone = request.form['phone']
    address = request.form['address']
    farm_size = request.form['farm_size']
    
    conn = get_db_connection()
    conn.execute('UPDATE users SET phone = ?, address = ?, farm_size = ? WHERE id = ?',
                (phone, address, farm_size, session['user_id']))
    conn.commit()
    conn.close()
    
    flash('Profile updated successfully!', 'success')
    return redirect(url_for('dashboard'))

@login_required
@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

@login_required
@app.route('/soil', methods=['GET', 'POST'])
def soil():

    # Load CSV data
    csv_data = []
    with open('data.csv', 'r') as f:
        reader = csv.DictReader(f)
        csv_data = list(reader)
    
    # Unique soils and places
    soils = sorted(list(set(row['Soil_Name'] for row in csv_data)))
    places = sorted(list(set(row['Place_Name'] for row in csv_data)))
    
    crops_recommended = None
    message = None
    
    if request.method == 'POST':
        selected_soil = request.form['soil'].strip()
        selected_place = request.form['place'].strip()
        
        matching_crops = set()
        matches_found = False
        
        for row in csv_data:
            if row['Soil_Name'].strip() == selected_soil and row['Place_Name'].strip() == selected_place:
                matches_found = True
                for crop in row['Crops_Grown'].split():
                    matching_crops.add(crop.strip())
        
        if matches_found:
            crops_recommended = sorted(list(matching_crops))
            message = f"Recommended crops for {selected_soil} in {selected_place}:"
        else:
            # Fallback: crops for soil OR place
            fallback_crops = set()
            for row in csv_data:
                if row['Soil_Name'].strip() == selected_soil or row['Place_Name'].strip() == selected_place:
                    for crop in row['Crops_Grown'].split():
                        fallback_crops.add(crop.strip())
            if fallback_crops:
                crops_recommended = sorted(list(fallback_crops))
                message = f"No exact match. Suggested crops for {selected_soil} or {selected_place}:"
            else:
                message = "No crop data available for selection."
    
    # Get user
    conn = get_db_connection()
    user = conn.execute('SELECT * FROM users WHERE id = ?', (session['user_id'],)).fetchone()
    conn.close()
    
    return render_template('soil.html', soils=soils, places=places, crops_recommended=crops_recommended, message=message, user=user)

if __name__ == '__main__':
    app.run(debug=True)

