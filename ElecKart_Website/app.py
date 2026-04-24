from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy
import json
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///eleckart.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# --- DATABASE MODELS ---
class Team(db.Model):
    id = db.Column(db.String(20), primary_key=True)
    password = db.Column(db.String(50))
    score = db.Column(db.Integer, default=80)
    coins = db.Column(db.Integer, default=1000)

class Part(db.Model):
    id = db.Column(db.String(20), primary_key=True)
    name = db.Column(db.String(100))
    cost = db.Column(db.Integer)
    stock = db.Column(db.Integer)

class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    team_id = db.Column(db.String(20))
    items_json = db.Column(db.Text) 
    total_cost = db.Column(db.Integer)
    status = db.Column(db.String(20), default='pending')
    timestamp = db.Column(db.String(20))

def init_db():
    db.create_all()
    if not Part.query.first():
        parts = [
            Part(id='p1', name='Arduino Uno', cost=500, stock=10),
            Part(id='p2', name='L298N Driver', cost=150, stock=8),
            Part(id='p3', name='Ultrasonic Sensor', cost=80, stock=15),
            Part(id='p4', name='Servo Motor', cost=120, stock=20),
            Part(id='p5', name='9V Battery', cost=50, stock=30)
        ]
        teams = [Team(id=f'TM-{i:02d}', password=f'volt{i:02d}') for i in range(1, 7)]
        db.session.add_all(parts + teams)
        db.session.commit()

# --- API ROUTES ---

@app.route('/')
def index(): return render_template('eleckart.html')

@app.route('/api/login', methods=['POST'])
def api_login():
    data = request.json
    role = data.get('role')
    pw = str(data.get('pass')).strip()
    if role == 'team':
        u = Team.query.filter_by(id=data.get('id').upper(), password=pw).first()
        if u: return jsonify({"success": True, "user": {"id": u.id, "coins": u.coins}})
    elif role == 'admin' and pw == 'admin123': return jsonify({"success": True})
    elif role == 'vol' and pw == 'vol123': return jsonify({"success": True})
    return jsonify({"success": False, "error": "Unauthorized"}), 401

@app.route('/api/sync')
def sync():
    return jsonify({
        "parts": [{"id":p.id,"name":p.name,"cost":p.cost,"stock":p.stock} for p in Part.query.all()],
        "teams": [{"id":t.id,"coins":t.coins,"score":t.score} for t in Team.query.all()],
        "orders": [{"id":f"EC-{o.id+1000}","db_id":o.id,"team":o.team_id,"items":json.loads(o.items_json),"total":o.total_cost,"status":o.status,"time":o.timestamp} for o in Order.query.all()]
    })

@app.route('/api/order', methods=['POST'])
def place_order():
    data = request.json
    team = Team.query.get(data['teamId'])
    if not team or team.coins < data['totalCost']: return jsonify({"success":False, "error":"Insufficient Coins"}), 400
    for item in data['items']:
        p = Part.query.get(item['id'])
        if p.stock < item['qty']: return jsonify({"success":False, "error":f"Out of stock: {p.name}"}), 400
    for item in data['items']:
        p = Part.query.get(item['id'])
        p.stock -= item['qty']
    team.coins -= data['totalCost']
    new_order = Order(team_id=data['teamId'], items_json=json.dumps(data['items']), total_cost=data['totalCost'], timestamp=datetime.now().strftime("%H:%M:%S"))
    db.session.add(new_order); db.session.commit()
    return jsonify({"success":True})

@app.route('/api/inventory', methods=['POST'])
def update_inventory():
    data = request.json
    p = Part.query.get(data['id'])
    p.stock, p.cost = int(data['stock']), int(data['cost'])
    db.session.commit(); return jsonify({"success":True})

@app.route('/api/status', methods=['POST'])
def update_status():
    o = Order.query.get(request.json['id'])
    o.status = 'fulfilled'
    db.session.commit(); return jsonify({"success":True})

if __name__ == '__main__':
    with app.app_context(): init_db()
    app.run(host='0.0.0.0', port=5000, debug=True)