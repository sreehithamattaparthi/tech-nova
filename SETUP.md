# Complete Setup Guide for PulseGuard AI

## 🚀 Quick Start (Windows - Choose One Method)

### Method 1: Automated Setup (Recommended)
1. **Install Python 3.8+** from https://www.python.org/downloads/
   - ⚠️ **IMPORTANT**: Check "Add Python to PATH" during installation
   - After installation, restart your computer

2. **Run Setup Script**:
   - Double-click `install.bat` in the project folder
   - Follow the prompts
   - Wait for installation to complete

3. **Run Application**:
   - Open Command Prompt/PowerShell in project folder
   - Run: `venv\Scripts\activate`
   - Run: `python run.py`
   - Open browser: http://localhost:5000

### Method 2: Manual Setup
1. **Install Python 3.8+**:
   - Download from https://www.python.org/downloads/
   - Install with "Add Python to PATH" checked

2. **Create Virtual Environment**:
   - Open Command Prompt in project folder
   - Run: `python -m venv venv`

3. **Activate Virtual Environment**:
   - Run: `venv\Scripts\activate`

4. **Install Dependencies**:
   - Run: `python -m pip install -r requirements.txt`

5. **Run Application**:
   - Run: `python run.py`
   - Open http://localhost:5000

---

## 🐧 Setup for Linux/MacOS

### Prerequisites
```bash
# Ubuntu/Debian
sudo apt-get update
sudo apt-get install python3 python3-pip python3-venv

# MacOS
brew install python3
```

### Installation
```bash
# Clone/navigate to project
cd path/to/PulseGuard-AI

# Make install script executable
chmod +x install.sh

# Run installation
./install.sh

# Activate virtual environment
source venv/bin/activate

# Run application
python run.py
```

### Access Application
Open browser: http://localhost:5000

---

## 🔧 Troubleshooting

### Python Not Found
**Error**: "Python was not found; run without arguments to install from the Microsoft Store"

**Solution**:
1. Uninstall any app execution aliases:
   - Settings → Apps → App execution aliases
   - Turn off "python.exe" and "python3.exe"
2. Install Python directly from https://www.python.org/downloads/
3. Restart computer
4. Try again

### pip Not Found
**Error**: "pip : The term 'pip' is not recognized"

**Solution**:
Use: `python -m pip` instead of just `pip`

Example: `python -m pip install -r requirements.txt`

### Port 5000 Already in Use
**Error**: "Port 5000 already in use"

**Solution 1**: Stop other applications using port 5000

**Solution 2**: Change port in `run.py`:
```python
if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8080)  # Changed to 8080
```

Then access: http://localhost:8080

### Module Not Found
**Error**: "ModuleNotFoundError: No module named 'flask'"

**Solution**:
1. Ensure virtual environment is activated
2. Reinstall requirements:
   ```bash
   python -m pip install --requirements.txt --force-reinstall
   ```

### Database Error
**Error**: "sqlite3" or database-related errors

**Solution**:
Delete `pulseguard.db` if it exists:
```bash
rm pulseguard.db  # Linux/MacOS
del pulseguard.db # Windows
```
The database will be recreated on app startup.

---

## 📋 Project Structure After Installation

```
PulseGuard-AI/
├── venv/                    # Virtual environment (created after setup)
├── app/
│   ├── templates/          # HTML pages
│   ├── static/
│   │   ├── css/           # Stylesheets
│   │   └── js/            # JavaScript files
│   ├── __init__.py
│   ├── models.py
│   └── routes.py
├── models/                  # Trained ML models (created on first run)
├── logs/                    # Application logs (created on first run)
├── config.py
├── logger_config.py
├── ml_model.py
├── run.py                   # Main application file
├── requirements.txt         # Dependencies list
├── install.bat             # Windows installer
├── install.sh              # Linux/MacOS installer
├── setup.py               # Python setup script
└── README.md
```

---

## ✅ Verification Checklist

After installation, verify everything works:

- [ ] Python installed correctly: `python --version`
- [ ] Virtual environment created: `venv/` folder exists
- [ ] Dependencies installed: No errors from pip command
- [ ] Application starts: `python run.py` shows "Running on http://localhost:5000"
- [ ] Homepage loads: Open http://localhost:5000
- [ ] Prediction page works: Navigate to /predict
- [ ] Dashboard works: Navigate to /dashboard
- [ ] Health tips load: Navigate to /health-tips

---

## 🎯 Test the Application

1. **Go to Prediction Page**: http://localhost:5000/predict

2. **Enter Sample Data**:
   - Age: 45
   - Weight: 75 kg
   - Height: 175 cm
   - Heart Rate: 72 bpm
   - Sodium Intake: 2500 mg
   - Physical Activity: 150 min/week
   - Stress Level: 5
   - Alcohol: 2 drinks/week
   - Sleep: 7.5 hours
   - Water: 2000 ml/day

3. **Click "Get Prediction"**

4. **Check Results**: Should show prediction category and recommendations

5. **View Dashboard**: Go to /dashboard to see recorded predictions

---

## 🛑 Stopping the Application

Press `Ctrl+C` in the terminal running the application.

---

## 🚀 Deployment (Advanced)

For production deployment:

1. **Use Production WSGI Server**:
   ```bash
   python -m pip install gunicorn
   gunicorn -b 0.0.0.0:5000 run:app
   ```

2. **Set Production Environment**:
   ```bash
   set FLASK_ENV=production  # Windows
   export FLASK_ENV=production  # Linux/MacOS
   ```

3. **Use Reverse Proxy** (Nginx/Apache)

4. **Enable SSL/TLS**

5. **Set Strong SECRET_KEY** in `.env`

---

## 📞 Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| ModuleNotFoundError | Activate virtual environment |
| Port in use | Change port in run.py or kill process using port 5000 |
| DATABASE_URI Error | Delete pulseguard.db and restart |
| Slow first load | ML model is training - wait for completion |
| CORS errors | Not applicable for this local setup |
| Template not found | Ensure run.py is in project root |

---

## 💡 Tips

- **Keep Terminal Open**: While running `python run.py`, keep the terminal open
- **View Logs**: Check `logs/` folder for application logs
- **Database**: SQLite database auto-created at `pulseguard.db`
- **Models**: ML model saved to `models/bp_model.pkl`
- **Development**: Run with `FLASK_ENV=development` for auto-reload
- **Debugging**: Check browser console (F12) for JavaScript errors

---

**Version**: 1.0.0  
**Status**: Production Ready ✅

Happy coding! 🎉
