# 🚀 PulseBoard Monitoring System

> 🚀 A production-style API & website monitoring system with real-time status tracking and performance visualization.

PulseBoard is a real-time API and website monitoring system built using FastAPI. It performs automated health checks, tracks uptime, measures response latency, and visualizes performance with an interactive dashboard.

---

## ✨ Features

- 🔄 Scheduled monitoring using APScheduler  
- ⚡ FastAPI backend with async requests  
- 📊 Uptime percentage calculation  
- 🟢 Status detection (UP / SLOW / DOWN)  
- ⏱️ Response time tracking  
- 📈 Interactive charts (Chart.js)  
- ⏸️ Pause / Resume monitors  
- ❌ Delete monitors  
- 🌐 Public status pages  

---

## 🛠️ Tech Stack

- Python  
- FastAPI  
- APScheduler  
- SQLite  
- Jinja2  
- Chart.js  
- HTML / CSS  

---

## 🚀 How It Works

1. User adds a website/API to monitor  
2. Background scheduler runs every 60 seconds  
3. System sends HTTP request using async httpx  
4. Response is analyzed:
   - Status code  
   - Response time  
   - Keyword match (optional)  
5. Data is stored in database  
6. Dashboard updates in real-time  

---

## 📸 Screenshots

### Dashboard
![Dashboard](screenshots/dashboard.png)

### Monitor Detail (Chart View)
![Details](screenshots/details.png)

### Public Status Page
![Public](screenshots/public.png)

---

## 📦 Run Locally

### 1. Clone the repository
git clone https://github.com/DababykogitarI/pulseboard-monitoring-system.git  
cd pulseboard-monitoring-system  

### 2. Create virtual environment
python -m venv venv  

### 3. Activate environment
venv\Scripts\activate  

### 4. Install dependencies
pip install -r requirements.txt  

### 5. Run the app
python -m uvicorn app.main:app --reload  

### 6. Open in browser
http://127.0.0.1:8000  

---

## 🚧 Future Improvements

- 🔔 Email / Discord alerts  
- 📊 Advanced analytics & charts  
- ☁️ Cloud deployment (Render / AWS)  
- 🗄️ PostgreSQL database  
- 🔐 User authentication system  

---

## 👨‍💻 Author

Mansi Khand  
