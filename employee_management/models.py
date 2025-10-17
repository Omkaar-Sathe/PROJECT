from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Employee(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    department = db.Column(db.String(50))
    salary = db.Column(db.Float)
    date_joined = db.Column(db.DateTime, default=datetime.utcnow)

    def _repr_(self):
        return f"<Employee {self.name}>"