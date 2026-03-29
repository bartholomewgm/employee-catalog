from app import db
from datetime import datetime


class Employee(db.Model):
    __tablename__ = "employees"

    id = db.Column(db.Integer, primary_key=True)

    full_name = db.Column(db.String(255), nullable=False)
    position = db.Column(db.String(255), nullable=False)

    hire_date = db.Column(db.Date, nullable=False, default=datetime.utcnow)
    salary = db.Column(db.Float, nullable=False)

    manager_id = db.Column(db.Integer, db.ForeignKey(
        'employees.id'), nullable=True)

    # Связь начальник -> подчиненные
    manager = db.relationship(
        'Employee',
        remote_side=[id],
        backref='subordinates'
    )

    def __repr__(self):
        return f"<Employee {self.full_name}>"
