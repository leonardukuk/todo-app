from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:@localhost/todo_app_db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(200))
    category = db.Column(db.String(50))
    priority = db.Column(db.String(20)) # Low, Medium, High
    due_date = db.Column(db.String(20))
    status = db.Column(db.String(20), default='pending') # pending, completed

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    tasks = Task.query.all()
    return jsonify([{'id': t.id, 'title': t.title, 'category': t.category, 'priority': t.priority, 'due_date': t.due_date, 'status': t.status} for t in tasks])

@app.route('/api/tasks', methods=['POST'])
def add_task():
    data = request.json
    new_task = Task(title=data['title'], category=data['category'], priority=data['priority'], due_date=data['due_date'])
    db.session.add(new_task)
    db.session.commit()
    return jsonify({'message': 'Task added!'}), 201

@app.route('/api/tasks/<int:id>', methods=['PUT', 'DELETE'])
def manage_task(id):
    task = Task.query.get_or_404(id)
    if request.method == 'DELETE':
        db.session.delete(task)
    else:
        task.status = 'completed' if task.status == 'pending' else 'pending'
    db.session.commit()
    return jsonify({'message': 'Success'})

if __name__ == '__main__':
    app.run(debug=True)