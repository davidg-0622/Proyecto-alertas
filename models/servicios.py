from utils.db import db


    
class Archivo_maestro(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    codigo_de_aplicacion = db.Column(db.String(100), nullable=False)
    nombre_del_servicio = db.Column(db.String(100), nullable=False)
    horario_de_promesa = db.Column(db.String(200), nullable=True)
    elemento_de_configuracion = db.Column(db.String(100), nullable=False)
    grupo_helix = db.Column(db.String(100), nullable=False)
    nombre_grupo_stand_by = db.Column(db.String(200), nullable=True)
    nombre_del_lider = db.Column(db.String(100), nullable=False)
    contacto_del_lider = db.Column(db.String(100), nullable=False)
    ingeniero_confiabilidad_sre = db.Column(db.String(200), nullable=True)
    runbook = db.Column(db.String(100), nullable=False)
    carpeta_servicios_entregados = db.Column(db.String(100), nullable=False)
    relacion_de_servicios = db.Column(db.String(200), nullable=True)
    servicio_especial = db.Column(db.String(200), nullable=True)
    servicio_clave = db.Column(db.String(200), nullable=True)
    encargado_cgm = db.Column(db.String(250), nullable=True)
    

    def __init__(self, codigo_de_aplicacion, nombre_del_servicio,horario_de_promesa, elemento_de_configuracion, grupo_helix, nombre_grupo_stand_by, nombre_del_lider, contacto_del_lider, ingeniero_confiabilidad_sre, runbook, carpeta_servicios_entregados, relacion_de_servicios):
        self.codigo_de_aplicacion = codigo_de_aplicacion
        self.nombre_del_servicio = nombre_del_servicio
        self.horario_de_promesa = horario_de_promesa
        self.elemento_de_configuracion = elemento_de_configuracion
        self.grupo_helix = grupo_helix
        self.nombre_grupo_stand_by = nombre_grupo_stand_by
        self.nombre_del_lider = nombre_del_lider
        self.contacto_del_lider = contacto_del_lider
        self.ingeniero_confiabilidad_sre = ingeniero_confiabilidad_sre
        self.runbook = runbook
        self.carpeta_servicios_entregados = carpeta_servicios_entregados
        self.relacion_de_servicios = relacion_de_servicios
        self.servicio_especial = servicio_especial
        self.servicio_clave = servicio_clave
        self.encargado_cgm = encargado_cgm      
        
