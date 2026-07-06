# Krishiconnect - Smart Digital Agriculture Support System

## Project Overview
- **Project Name**: Krishiconnect
- **Type**: Web Application (Agriculture Support System)
- **Core Functionality**: A digital platform providing farmers with crop advisory, weather updates, market prices, and comprehensive farm management tools
- **Target Users**: Farmers (primary), Administrators (secondary)

## Technology Stack
- **Frontend**: HTML5, CSS3, JavaScript
- **Backend**: Python with Flask
- **Database**: SQLite
- **Additional**: Font Awesome for icons

## File Structure
```
krishiconnect/
├── app.py                 # Main Flask application
├── database.db            # SQLite database (auto-created)
├── static/
│   ├── css/
│   │   ├── style.css      # Main stylesheet
│   │   └── dashboard.css  # Dashboard styles
│   └── js/
│       ├── main.js        # Main JavaScript
│       └── dashboard.js   # Dashboard JavaScript
├── templates/
│   ├── index.html         # Home page
│   ├── login.html         # Farmer login
│   ├── register.html      # Farmer registration
│   ├── admin_login.html   # Admin login
│   ├── dashboard.html     # Main dashboard
│   └── admin_dashboard.html # Admin dashboard
└── PLAN.md                # This file
```

## Database Schema

### Users Table (farmers)
- id (PRIMARY KEY)
- username (UNIQUE)
- email (UNIQUE)
- password (hashed)
- phone
- address
- farm_size
- created_at

### Admins Table
- id (PRIMARY KEY)
- email (UNIQUE)
- password (hashed)
- secret_key
- created_at

### Crop Data Table
- id (PRIMARY KEY)
- crop_name
- season
- fertilizer_recommendations
- irrigation_schedule
- pest_alerts

### Market Data Table
- id (PRIMARY KEY)
- crop_name
- price_per_quintal
- demand_level
- supply_info
- updated_at

### Weather Data Table
- id (PRIMARY KEY)
- region
- temperature
- humidity
- rainfall
- forecast

### Soil Data Table
- id (PRIMARY KEY)
- region
- ph_level
- nitrogen_content
- phosphorus_content
- potassium_content
- recommendations

## Features

### 1. Home Page (index.html)
- Hero section with Krishiconnect branding
- About section describing the platform
- Features overview
- Top navigation bar:
  - Login button
  - Register button
  - Admin Login button

### 2. Authentication System
- **Farmer Registration**: Username, email, password, phone, address, farm size
- **Farmer Login**: Email and password validation
- **Admin Login**: Email, password, and secret key validation

### 3. Farmer Dashboard Modules
1. **User Management Module**
   - View profile
   - Update profile information

2. **Crop Advisory Module**
   - Crop recommendations by season
   - Fertilizer suggestions
   - Irrigation scheduling
   - Pest and disease alerts

3. **Weather and Soil Information Module**
   - Real-time weather updates
   - Soil health information
   - Seasonal farming guidance

4. **Market Information Module**
   - Current crop market prices
   - Demand and supply insights

### 4. Admin Dashboard Modules
1. **User Management Module**
   - View all registered farmers
   - Manage user records

2. **Crop Advisory Module**
   - Add/Update crop recommendations
   - Manage fertilizer suggestions
   - Update irrigation schedules
   - Post pest alerts

3. **Weather and Soil Information Module**
   - Update weather data
   - Manage soil health information

4. **Market Information Module**
   - Update crop prices
   - Manage demand/supply data

5. **Admin Module**
   - System performance monitoring
   - Generate reports and analytics

## Security Features
- Password hashing (Werkzeug)
- Session management
- Route protection
- Admin secret key validation
- Input validation

## Implementation Steps
1. Create project structure
2. Set up Flask application with database
3. Create HTML templates
4. Implement CSS styling
5. Add JavaScript functionality
6. Test and verify all features

