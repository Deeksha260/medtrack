from flask import Flask
from config import Config
from routes.main import main_bp
from routes.auth import auth_bp
from routes.patient import patient_bp
from routes.doctor import doctor_bp

app = Flask(__name__)
app.config.from_object(Config)

# Register blueprints
app.register_blueprint(main_bp)
app.register_blueprint(auth_bp)
app.register_blueprint(patient_bp)
app.register_blueprint(doctor_bp)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=Config.DEBUG)
