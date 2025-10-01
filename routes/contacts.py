from flask import Blueprint, render_template, request, url_for, redirect
from models.contact import Contactsdb
from utils.db import db


contacts = Blueprint('contacts', __name__)

@contacts.route('/')
def index():

    return render_template('index.html')


@contacts.route('/new', methods=['GET', 'POST'])
def add_contact():
    if request.method == 'POST':
        fullname = request.form.get('fullname')
        email = request.form.get('email')
        phone = request.form.get('phone')   
        # Aquí puedes agregar la lógica para guardar el contacto en la base de datos
        new_contact = Contactsdb(fullname=fullname, email=email, phone=phone)
        db.session.add(new_contact)
        db.session.commit()
        return render_template('index.html')
    return render_template('index.html')



###################listar contactos#########################
@contacts.route('/listar', methods=['GET'])
def list_contacts():
    contacts = Contactsdb.query.all()
    return render_template('listar.html', contacts=contacts)


#########################Actualizar contactos#########################


@contacts.route('/update/<int:id>', methods=['GET', 'POST'])
def update_contact(id):
    contact = Contactsdb.query.get(id)
    if request.method == 'POST':
        contact.fullname = request.form.get('fullname')
        contact.email = request.form.get('email')
        contact.phone = request.form.get('phone')
        db.session.commit()
        return render_template('index.html')
    return render_template('index.html')


#########################Eliminar contactos#########################


@contacts.route('/delete/<int:contact_id>', methods=['POST'])
def delete_contact(contact_id):
    contact = Contactsdb.query.get(contact_id)

    if contact:  # si existe
        db.session.delete(contact)
        db.session.commit()
        message = "Contacto eliminado exitosamente."
    else:
        message = f"No se encontró el contacto con id {contact_id}."

    # 👇 consulta todos los contactos en la base de datos
    contacts_list = Contactsdb.query.all()

    return render_template('listar.html', contacts=contacts_list, message=message)

