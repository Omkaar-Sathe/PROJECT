from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from models import db, Employee

employee_bp = Blueprint('employee', _name_)

@employee_bp.route('/employees', methods=['POST'])
@jwt_required()
def add_employee():
    data = request.get_json()
    new_emp = Employee(name=data['name'], department=data['department'], salary=data['salary'])
    db.session.add(new_emp)
    db.session.commit()
    return jsonify({"msg": "Employee added successfully"}), 201

@employee_bp.route('/employees', methods=['GET'])
@jwt_required()
def get_employees():
    employees = Employee.query.all()
    return jsonify([{"id": e.id, "name": e.name, "department": e.department, "salary": e.salary} for e in employees])

@employee_bp.route('/employees/<int:id>', methods=['PUT'])
@jwt_required()
def update_employee(id):
    data = request.get_json()
    emp = Employee.query.get_or_404(id)
    emp.name = data.get('name', emp.name)
    emp.department = data.get('department', emp.department)
    emp.salary = data.get('salary', emp.salary)
    db.session.commit()
    return jsonify({"msg": "Employee updated successfully"})

@employee_bp.route('/employees/<int:id>', methods=['DELETE'])
@jwt_required()
def delete_employee(id):
    emp = Employee.query.get_or_404(id)
    db.session.delete(emp)
    db.session.commit()
    return jsonify({"msg": "Employee deleted"})