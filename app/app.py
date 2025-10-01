from flask import Flask
from routes.contacts import contacts
from routes.servicios import servicios
from utils.db import db

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:123456@localhost/afectaciones_coes'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'your_secret_key'

# inicializar db con la app
db.init_app(app)

# registrar blueprint
app.register_blueprint(contacts)
app.register_blueprint(servicios)






















