
from flask import Blueprint, render_template, request, url_for, redirect, flash
from models.servicios import Archivo_maestro
from utils.db import db

# Blueprint
servicios = Blueprint('servicios', __name__)

# LISTAR SERVICIOS
@servicios.route('/servicios')
def index():
    servicios_list = Archivo_maestro.query.all()
    return render_template('servicios/index.html', servicios=servicios_list)

# AGREGAR SERVICIO
@servicios.route('/add_servicio', methods=['GET', 'POST'])
def add_servicio():
    if request.method == 'POST':
        # capturar datos del formulario
        codigo_de_aplicacion = request.form.get('codigo_de_aplicacion')
        nombre_del_servicio = request.form.get('nombre_del_servicio')
        horario_de_promesa = request.form.get('horario_de_promesa')
        elemento_de_configuracion = request.form.get('elemento_de_configuracion')
        grupo_helix = request.form.get('grupo_helix')
        nombre_grupo_stand_by = request.form.get('nombre_grupo_stand_by')
        nombre_del_lider = request.form.get('nombre_del_lider')
        contacto_del_lider = request.form.get('contacto_del_lider')
        ingeniero_confiabilidad_sre = request.form.get('ingeniero_confiabilidad_sre')
        runbook = request.form.get('runbook')
        carpeta_servicios_entregados = request.form.get('carpeta_servicios_entregados')
        relacion_de_servicios = request.form.get('relacion_de_servicios')
        servicio_especial = request.form.get('servicio_especial')
        servicio_clave = request.form.get('servicio_clave')
        encargado_cgm = request.form.get('encargado_cgm')
        
        # crear objeto
        new_servicio = Archivo_maestro(
            codigo_de_aplicacion=codigo_de_aplicacion,
            nombre_del_servicio=nombre_del_servicio,
            horario_de_promesa=horario_de_promesa,
            elemento_de_configuracion=elemento_de_configuracion,
            grupo_helix=grupo_helix,
            nombre_grupo_stand_by=nombre_grupo_stand_by,
            nombre_del_lider=nombre_del_lider,
            contacto_del_lider=contacto_del_lider,
            ingeniero_confiabilidad_sre=ingeniero_confiabilidad_sre,
            runbook=runbook,
            carpeta_servicios_entregados=carpeta_servicios_entregados,
            relacion_de_servicios=relacion_de_servicios,
            servicio_especial=servicio_especial,
            servicio_clave=servicio_clave,
            encargado_cgm=encargado_cgm,
            
        )

        # guardar en BD
        db.session.add(new_servicio)
        db.session.commit()

        # redirigir a lista de servicios
        return redirect(url_for('contacts.index'))

    # si es GET, mostrar formulario
    return render_template('servicios/add_servicio.html')




############################ listar servicios #####################################
from flask import request
from math import ceil

@servicios.route('/listar_servicios', methods=['GET', 'POST'])
def listar_servicios():
    filtro = request.form.get('filtro', '') if request.method == 'POST' else request.args.get('filtro', '')
    
    page = request.args.get('page', 1, type=int)  # página actual
    per_page = 5  # cantidad de registros por página

    query = Archivo_maestro.query

    if filtro:
        from sqlalchemy import or_
        query = query.filter(
            or_(
                Archivo_maestro.codigo_de_aplicacion.ilike(f'%{filtro}%'),
                Archivo_maestro.nombre_del_servicio.ilike(f'%{filtro}%'),
                Archivo_maestro.horario_de_promesa.ilike(f'%{filtro}%'),
                Archivo_maestro.elemento_de_configuracion.ilike(f'%{filtro}%'),
                Archivo_maestro.grupo_helix.ilike(f'%{filtro}%'),
                Archivo_maestro.nombre_grupo_stand_by.ilike(f'%{filtro}%'),
                Archivo_maestro.nombre_del_lider.ilike(f'%{filtro}%'),
                Archivo_maestro.contacto_del_lider.ilike(f'%{filtro}%'),
                Archivo_maestro.ingeniero_confiabilidad_sre.ilike(f'%{filtro}%'),
                Archivo_maestro.runbook.ilike(f'%{filtro}%'),
                Archivo_maestro.carpeta_servicios_entregados.ilike(f'%{filtro}%'),
                Archivo_maestro.relacion_de_servicios.ilike(f'%{filtro}%'),
                Archivo_maestro.servicio_especial.ilike(f'%{filtro}%'),
                Archivo_maestro.servicio_clave.ilike(f'%{filtro}%'),
                Archivo_maestro.encargado_cgm.ilike(f'%{filtro}%')
            )
        )

    total = query.count()
    servicios = query.order_by(Archivo_maestro.id).offset((page - 1) * per_page).limit(per_page).all()
    total_pages = ceil(total / per_page)

    return render_template(
        'servicios/listar_servicios.html',
        servicios=servicios,
        filtro=filtro,
        page=page,
        total_pages=total_pages
    )


############################ editar servicio #####################################
@servicios.route('/edit_servicios/<int:id>', methods=['GET', 'POST'])
def edit_servicio(id):
    servicio = Archivo_maestro.query.get_or_404(id)

    if request.method == 'POST':
        servicio.codigo_de_aplicacion = request.form['codigo_de_aplicacion']
        servicio.nombre_del_servicio = request.form['nombre_del_servicio']
        servicio.horario_de_promesa = request.form.get('horario_de_promesa', '')
        servicio.elemento_de_configuracion = request.form['elemento_de_configuracion']
        servicio.grupo_helix = request.form['grupo_helix']
        servicio.nombre_grupo_stand_by = request.form.get('nombre_grupo_stand_by', '')
        servicio.nombre_del_lider = request.form['nombre_del_lider']
        servicio.contacto_del_lider = request.form['contacto_del_lider']
        servicio.ingeniero_confiabilidad_sre = request.form.get('ingeniero_confiabilidad_sre', '')
        servicio.runbook = request.form['runbook']
        servicio.carpeta_servicios_entregados = request.form['carpeta_servicios_entregados']
        servicio.relacion_de_servicios = request.form.get('relacion_de_servicios', '')
        servicio.servicio_especial = request.form.get('servicio_especial', '')
        servicio.servicio_clave = request.form.get('servicio_clave', '')
        servicio.encargado_cgm = request.form.get('encargado_cgm', '')

        db.session.commit()
        return redirect(url_for('servicios.listar_servicios'))

    return render_template('servicios/edit_servicio.html', servicio=servicio)


############################ eliminar servicio #####################################
@servicios.route('/delete_servicio/<int:id>', methods=['POST'])
def delete_servicio(id):
    servicio = Archivo_maestro.query.get_or_404(id)
    try:
        db.session.delete(servicio)
        db.session.commit()
        flash(f'Servicio {servicio.nombre_del_servicio} eliminado correctamente.', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error al eliminar el servicio: {e}', 'danger')
    return redirect(url_for('servicios.listar_servicios'))

