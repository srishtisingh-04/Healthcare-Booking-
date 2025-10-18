# Healthcare Appointment Management System - IntelliJ Setup Guide

## 🚀 Complete Setup Instructions for IntelliJ IDEA

### **Step 1: Transfer Project Files**
1. Copy the entire `Healthcare` folder to your other laptop
2. Ensure all files are transferred:
   ```
   Healthcare/
   ├── backend/
   │   ├── app.py
   │   └── templates/
   │       ├── base.html
   │       ├── index.html
   │       ├── book.html
   │       ├── view.html
   │       └── admin.html
   ├── database/
   │   ├── complete_setup.sql
   │   └── config_instructions.txt
   ├── requirements.txt
   └── README.md
   ```

### **Step 2: Open Project in IntelliJ IDEA**
1. **Open IntelliJ IDEA**
2. **File → Open** (or **Open or Import**)
3. **Select the Healthcare folder**
4. **Choose "Open as Project"**

### **Step 3: Configure Python Interpreter**
1. **File → Settings** (or **IntelliJ IDEA → Preferences** on Mac)
2. **Project → Python Interpreter**
3. **Click the gear icon → Add**
4. **Choose "System Interpreter"**
5. **Select your Python installation** (Python 3.7+)
6. **Click OK**

### **Step 4: Install Dependencies**
**Option A: Using IntelliJ Terminal**
1. **View → Tool Windows → Terminal**
2. Run: `pip install -r requirements.txt`

**Option B: Using IntelliJ Package Manager**
1. **File → Settings → Project → Python Interpreter**
2. **Click "+" button**
3. **Search and install each package:**
   - Flask==2.3.3
   - Flask-SQLAlchemy==3.0.5
   - PyMySQL==1.1.0
   - python-dotenv==1.0.0
   - Werkzeug==2.3.7

### **Step 5: Database Setup (MySQL)**
1. **Open MySQL Workbench**
2. **Run the script:** `database/complete_setup.sql`
3. **Verify database creation:**
   ```sql
   SHOW DATABASES;
   USE healthcare_db;
   SHOW TABLES;
   ```

### **Step 6: Configure Database Connection**
1. **Open `backend/app.py`**
2. **Update line 9** with your MySQL credentials:
   ```python
   app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://username:password@localhost:3306/healthcare_db'
   ```
   
   **Common configurations:**
   - Default: `mysql://root:password@localhost:3306/healthcare_db`
   - No password: `mysql://root:@localhost:3306/healthcare_db`
   - Different port: `mysql://root:password@localhost:3307/healthcare_db`

### **Step 7: Run Configuration Setup**
1. **Run → Edit Configurations**
2. **Click "+" → Python**
3. **Configure:**
   - **Name:** Healthcare App
   - **Script path:** `backend/app.py`
   - **Working directory:** `Healthcare` (project root)
   - **Python interpreter:** Your configured interpreter
4. **Click OK**

### **Step 8: Run the Application**
**Option A: Using Run Configuration**
1. **Select "Healthcare App" from dropdown**
2. **Click the green play button** ▶️

**Option B: Using Terminal**
1. **View → Tool Windows → Terminal**
2. **Run:** `python backend/app.py`

### **Step 9: Test the Application**
1. **Open browser:** `http://localhost:5000`
2. **Test all features:**
   - Home page loads
   - Book appointment form
   - View appointments
   - Admin dashboard

## 🔧 **IntelliJ IDEA Specific Tips**

### **Enable Flask Support:**
1. **File → Settings → Languages & Frameworks → Python → Flask**
2. **Check "Enable Flask Support"**
3. **Flask project root:** Select your project folder
4. **Flask app:** `backend/app.py`

### **Debug Configuration:**
1. **Run → Edit Configurations**
2. **Add Python configuration**
3. **Script:** `backend/app.py`
4. **Environment variables:** (if needed)
5. **Enable "Attach to subprocess automatically"**

### **Code Completion:**
1. **File → Settings → Editor → General → Code Completion**
2. **Enable "Show suggestions as you type"**
3. **Install Python plugin if not already installed**

## 🐛 **Troubleshooting**

### **Common Issues:**

1. **"Module not found" errors:**
   - Check Python interpreter is set correctly
   - Verify packages are installed in the right environment

2. **Database connection errors:**
   - Ensure MySQL server is running
   - Check credentials in `app.py`
   - Verify database exists

3. **Port already in use:**
   - Change port in `app.py`: `app.run(debug=True, port=5001)`

4. **Template not found:**
   - Ensure `template_folder='templates'` in Flask config
   - Check file paths are correct

### **MySQL Workbench Tips:**
- **Test connection** before running the app
- **Check if MySQL service is running**
- **Verify user permissions**

## 📱 **Testing Checklist**
- [ ] Project opens in IntelliJ
- [ ] Python interpreter configured
- [ ] Dependencies installed
- [ ] Database created successfully
- [ ] App runs without errors
- [ ] Home page loads
- [ ] Booking form works
- [ ] Admin dashboard accessible
- [ ] Real-time updates work

## 🎯 **Final Notes**
- **Debug mode is ON** for development
- **Database auto-creates** tables on first run
- **Sample data** is included for testing
- **All features** are fully functional

**Your Healthcare Appointment Management System is ready to use!** 🏥✨
