from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from db import (
    add_user, get_users,
    add_patient, get_patients,
    add_doctor, get_doctors,
    add_appointment, get_appointments,
    add_medicine, get_medicines,
    add_bill, get_bills,
    add_lab, get_labs,
    add_ward, get_wards
)
from models import bcrypt

api = Blueprint("api", __name__)

# ---------------- AUTH ----------------
@api.route("/login", methods=["POST"])
def login():
    data = request.json
    users = get_users()
    user = next((u for u in users if u["email"] == data['email']), None)
    if user and bcrypt.check_password_hash(user["password"], data['password']):
        token = create_access_token(identity={'email': user['email'], 'role': user['role']})
        return jsonify({"status": "success", "token": token})
    return jsonify({"status": "fail"}), 401

# ---------------- USERS ----------------
@api.route("/users/change-password", methods=["POST"])
@jwt_required()
def change_password():
    identity = get_jwt_identity()
    data = request.json
    users = get_users()
    user = next((u for u in users if u["email"] == identity['email']), None)
    if user:
        new_password_hash = bcrypt.generate_password_hash(data['new_password']).decode('utf-8')
        # Update password in SQL Server
        from db import connection, cursor
        cursor.execute("UPDATE Users SET password=? WHERE email=?", (new_password_hash, user["email"]))
        connection.commit()
        return jsonify({"msg": "password changed"})
    return jsonify({"msg": "user not found"}), 404

# ---------------- PATIENTS ----------------
@api.route("/patients", methods=["GET"])
def get_all_patients():
    return jsonify(get_patients())

@api.route("/patients", methods=["POST"])
def create_patient():
    data = request.json
    add_patient(
        name=data.get("name"),
        age=data.get("age"),
        gender=data.get("gender"),
        email=data.get("email"),
        phone=data.get("phone"),
        disease=data.get("disease"),
        doctor=data.get("doctor")
    )
    return jsonify({"msg": "Patient added successfully"})

# ---------------- DOCTORS ----------------
@api.route("/doctors", methods=["GET"])
def get_all_doctors():
    return jsonify(get_doctors())

@api.route("/doctors", methods=["POST"])
def create_doctor():
    data = request.json
    add_doctor(
        name=data.get("name"),
        specialization=data.get("specialization"),
        email=data.get("email"),
        phone=data.get("phone")
    )
    return jsonify({"msg": "Doctor added successfully"})

# ---------------- APPOINTMENTS ----------------
@api.route("/appointments", methods=["GET"])
def get_all_appointments():
    return jsonify(get_appointments())

@api.route("/appointments", methods=["POST"])
def create_appointment():
    data = request.json
    add_appointment(
        patient=data.get("patient"),
        doctor=data.get("doctor"),
        date=data.get("date"),
        time=data.get("time"),
        status=data.get("status")
    )
    return jsonify({"msg": "Appointment added successfully"})

# ---------------- PHARMACY ----------------
@api.route("/pharmacy", methods=["GET"])
def get_all_medicines():
    return jsonify(get_medicines())

@api.route("/pharmacy", methods=["POST"])
def create_medicine():
    data = request.json
    add_medicine(
        name=data.get("name"),
        quantity=data.get("quantity"),
        price=data.get("price")
    )
    return jsonify({"msg": "Medicine added successfully"})

# ---------------- BILLING ----------------
@api.route("/billing", methods=["GET"])
def get_all_bills():
    return jsonify(get_bills())

@api.route("/billing", methods=["POST"])
def create_bill():
    data = request.json
    add_bill(
        patient=data.get("patient"),
        amount=data.get("amount"),
        date=data.get("date")
    )
    return jsonify({"msg": "Bill added successfully"})

# ---------------- LABS ----------------
@api.route("/labs", methods=["GET"])
def get_all_labs():
    return jsonify(get_labs())

@api.route("/labs", methods=["POST"])
def create_lab():
    data = request.json
    add_lab(
        patient=data.get("patient"),
        test=data.get("test"),
        date=data.get("date"),
        status=data.get("status")
    )
    return jsonify({"msg": "Lab added successfully"})

# ---------------- WARDS ----------------
@api.route("/wards", methods=["GET"])
def get_all_wards():
    return jsonify(get_wards())

@api.route("/wards", methods=["POST"])
def create_ward():
    data = request.json
    add_ward(
        name=data.get("name"),
        beds=data.get("beds"),
        status=data.get("status")
    )
    return jsonify({"msg": "Ward added successfully"})
