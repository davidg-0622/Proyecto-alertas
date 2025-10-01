from app.app import app   # imp
from utils.db import db  # importa la instancia de db

with app.app_context():  # crea un contexto de aplicación
    db.create_all()  # crea las tablas en la base de datos  


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
    