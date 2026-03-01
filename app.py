import urllib
from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from datetime import timedelta
from models import db, bcrypt, User
from routes import api

# ---------------- APP ----------------
app = Flask(__name__)
CORS(app)

# ---------------- JWT ----------------
app.config['JWT_SECRET_KEY'] = 'replace-with-a-long-random-secret'
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=8)
jwt = JWTManager(app)

# ---------------- SQL SERVER CONNECTION ----------------
SERVER_NAME = r"DESKTOP-0KR1EVK\SQLEXPRESS"
DATABASE_NAME = "hospitalmanagement"
DRIVER = "ODBC Driver 17 for SQL Server"

params = urllib.parse.quote_plus(
    f"DRIVER={{{DRIVER}}};SERVER={SERVER_NAME};DATABASE={DATABASE_NAME};Trusted_Connection=yes;TrustServerCertificate=yes;"
)
app.config['SQLALCHEMY_DATABASE_URI'] = f"mssql+pyodbc:///?odbc_connect={params}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# ---------------- INIT ----------------
db.init_app(app)
bcrypt.init_app(app)
app.register_blueprint(api, url_prefix="/api")

with app.app_context():
    db.create_all()
    # Default admin
    if not User.query.filter_by(email="admin@local").first():
        pw = bcrypt.generate_password_hash("admin123").decode('utf-8')
        admin = User(email="admin@local", password=pw, role="admin")
        db.session.add(admin)
        db.session.commit()
        print("Default admin created -> email: admin@local  password: admin123")

# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
