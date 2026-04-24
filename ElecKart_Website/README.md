# ⚡ ElecKart: Competition Management System

ElecKart is a lightweight, offline-first inventory and bidding system for robotics competitions. It allows teams to purchase components using virtual currency while providing Staff and Admins with live oversight.

---

## 🛠️ Setup & Installation

### 1. Requirements
Ensure you have Python installed. Install the required dependencies via terminal:
pip install flask flask-sqlalchemy

### 2. File Organization
Your project should look like this:
project_folder/
├── app.py              # Backend Server
└── templates/
    └── eleckart.html   # Frontend UI

### 3. Initialize Database
Run the server for the first time to create the eleckart.db file:
python app.py

---

## ⚙️ Configuration (Pre-Competition)

To customize teams, parts, or starting balances, edit the init_db() function in app.py:

* Teams: Modify the range(1, 7) to change the number of teams, or manually add Team(id="NAME", password="PASS") objects.
* Parts: Add items to the parts list (e.g., Part(id='p7', name='IR Sensor', cost=100, stock=5)).
* Starting Coins: Change the default=1000 value in the Team class.

⚠️ IMPORTANT: If you change these values in the code, you MUST delete the existing eleckart.db file and restart the server for changes to take effect.

---

## 🌐 Offline Networking (Deployment)

1. Host Laptop: Connect to a local Wi-Fi router. 
2. Find IP: Open Command Prompt/Terminal and type ipconfig (Windows) or ifconfig (Mac). Note your IPv4 Address (e.g., 192.168.1.15).
3. Client Access: Teams on the same network can access the hub by entering http://[YOUR_IP]:5000 in their browser.

---

## 🔐 Credentials

| Role | Username / ID | Password |
| :--- | :--- | :--- |
| Admin | N/A | admin123 |
| Volunteer | N/A | vol123 |
| Teams | TM-01, TM-02, etc. | volt01, volt02, etc. |

---

## 📋 Features
* Teams: Live catalog, shopping cart, and personal order history.
* Volunteers: Real-time pickup queue and delivery confirmation.
* Admins: Live leaderboard, master order log, and instant price/stock adjustment.