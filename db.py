import pyodbc

# ---------------- SQL Server Connection ----------------
SERVER_NAME = r"DESKTOP-0KR1EVK\SQLEXPRESS"  # Tumhara actual server name
DATABASE_NAME = "hospitalmanagement"
DRIVER = "ODBC Driver 17 for SQL Server"

# Connection
connection = pyodbc.connect(
    f"DRIVER={{{DRIVER}}};"
    f"SERVER={SERVER_NAME};"
    f"DATABASE={DATABASE_NAME};"
    "Trusted_Connection=yes;TrustServerCertificate=yes;"
)

# Cursor to execute queries
cursor = connection.cursor()

# ---------------- CRUD FUNCTIONS ----------------

# ----- USERS -----
def add_user(email, password, role="admin"):
    cursor.execute("""
        INSERT INTO Users (email, password, role)
        VALUES (?, ?, ?)
    """, (email, password, role))
    connection.commit()

def get_users():
    cursor.execute("SELECT * FROM Users")
    rows = cursor.fetchall()
    result = []
    for r in rows:
        result.append({
            "id": r[0],
            "email": r[1],
            "password": r[2],
            "role": r[3]
        })
    return result

# ----- PATIENTS -----
def add_patient(name, age=None, gender=None, email=None, phone=None, disease=None, doctor=None):
    cursor.execute("""
        INSERT INTO Patients (name, age, gender, email, phone, disease, doctor)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (name, age, gender, email, phone, disease, doctor))
    connection.commit()

def get_patients():
    cursor.execute("SELECT * FROM Patients")
    rows = cursor.fetchall()
    result = []
    for r in rows:
        result.append({
            "id": r[0],
            "name": r[1],
            "age": r[2],
            "gender": r[3],
            "email": r[4],
            "phone": r[5],
            "disease": r[6],
            "doctor": r[7]
        })
    return result

# ----- DOCTORS -----
def add_doctor(name, specialization=None, email=None, phone=None):
    cursor.execute("""
        INSERT INTO Doctors (name, specialization, email, phone)
        VALUES (?, ?, ?, ?)
    """, (name, specialization, email, phone))
    connection.commit()

def get_doctors():
    cursor.execute("SELECT * FROM Doctors")
    rows = cursor.fetchall()
    result = []
    for r in rows:
        result.append({
            "id": r[0],
            "name": r[1],
            "specialization": r[2],
            "email": r[3],
            "phone": r[4]
        })
    return result

# ----- APPOINTMENTS -----
def add_appointment(patient=None, doctor=None, date=None, time=None, status=None):
    cursor.execute("""
        INSERT INTO Appointments (patient, doctor, date, time, status)
        VALUES (?, ?, ?, ?, ?)
    """, (patient, doctor, date, time, status))
    connection.commit()

def get_appointments():
    cursor.execute("SELECT * FROM Appointments")
    rows = cursor.fetchall()
    result = []
    for r in rows:
        result.append({
            "id": r[0],
            "patient": r[1],
            "doctor": r[2],
            "date": r[3],
            "time": r[4],
            "status": r[5]
        })
    return result

# ----- PHARMACY -----
def add_medicine(name, quantity=None, price=None):
    cursor.execute("""
        INSERT INTO Pharmacy (name, quantity, price)
        VALUES (?, ?, ?)
    """, (name, quantity, price))
    connection.commit()

def get_medicines():
    cursor.execute("SELECT * FROM Pharmacy")
    rows = cursor.fetchall()
    result = []
    for r in rows:
        result.append({
            "id": r[0],
            "name": r[1],
            "quantity": r[2],
            "price": r[3]
        })
    return result

# ----- BILLING -----
def add_bill(patient=None, amount=None, date=None):
    cursor.execute("""
        INSERT INTO Billing (patient, amount, date)
        VALUES (?, ?, ?)
    """, (patient, amount, date))
    connection.commit()

def get_bills():
    cursor.execute("SELECT * FROM Billing")
    rows = cursor.fetchall()
    result = []
    for r in rows:
        result.append({
            "id": r[0],
            "patient": r[1],
            "amount": r[2],
            "date": r[3]
        })
    return result

# ----- LABS -----
def add_lab(patient=None, test=None, date=None, status=None):
    cursor.execute("""
        INSERT INTO Labs (patient, test, date, status)
        VALUES (?, ?, ?, ?)
    """, (patient, test, date, status))
    connection.commit()

def get_labs():
    cursor.execute("SELECT * FROM Labs")
    rows = cursor.fetchall()
    result = []
    for r in rows:
        result.append({
            "id": r[0],
            "patient": r[1],
            "test": r[2],
            "date": r[3],
            "status": r[4]
        })
    return result

# ----- WARDS -----
def add_ward(name=None, beds=None, status=None):
    cursor.execute("""
        INSERT INTO Wards (name, beds, status)
        VALUES (?, ?, ?)
    """, (name, beds, status))
    connection.commit()

def get_wards():
    cursor.execute("SELECT * FROM Wards")
    rows = cursor.fetchall()
    result = []
    for r in rows:
        result.append({
            "id": r[0],
            "name": r[1],
            "beds": r[2],
            "status": r[3]
        })
    return result

