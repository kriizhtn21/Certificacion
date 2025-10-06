from base.config.mysqlconnection import connectToMySQL
from datetime import datetime

class Asesoria:
    def __init__(self, data):
        self.id = data['id']
        self.usuario_id = data['usuario_id']
        self.materia = data['materia']
        self.descripcion = data['descripcion']
        self.fecha_solicitud = data['fecha_solicitud']
        self.hora_solicitud = data['hora_solicitud']
        self.estado = data.get('estado', 'pendiente')
        self.created_at = data['created_at']
        self.updated_at = data['updated_at']

    @classmethod
    def obtener_todas(cls):
        query = """
        SELECT a.*, 
               u.nombre, u.apellido, u.email,
               t.nombre as tutor_nombre, t.apellido as tutor_apellido, t.email as tutor_email
        FROM asesorias a 
        JOIN usuarios u ON a.usuario_id = u.id 
        LEFT JOIN usuarios t ON a.tutor_id = t.id
        WHERE a.fecha_solicitud >= CURDATE()
        ORDER BY a.created_at DESC;
        """
        resultados = connectToMySQL("tutoriza").query_db(query)
        return resultados

    @classmethod
    def obtener_por_id(cls, data):
        query = """
        SELECT a.*, 
               u.nombre, u.apellido, u.email,
               t.nombre as tutor_nombre, t.apellido as tutor_apellido, t.email as tutor_email
        FROM asesorias a 
        JOIN usuarios u ON a.usuario_id = u.id 
        LEFT JOIN usuarios t ON a.tutor_id = t.id
        WHERE a.id = %(id)s;
        """
        resultado = connectToMySQL("tutoriza").query_db(query, data)
        if resultado:
            return resultado[0]
        return None

    @classmethod
    def obtener_por_usuario(cls, data):
        query = """
        SELECT a.*, 
               u.nombre, u.apellido, u.email,
               t.nombre as tutor_nombre, t.apellido as tutor_apellido, t.email as tutor_email
        FROM asesorias a 
        JOIN usuarios u ON a.usuario_id = u.id 
        LEFT JOIN usuarios t ON a.tutor_id = t.id
        WHERE a.usuario_id = %(usuario_id)s 
        ORDER BY a.created_at DESC;
        """
        return connectToMySQL("tutoriza").query_db(query, data)

    @classmethod
    def crear(cls, data):
        query = """
        INSERT INTO asesorias (usuario_id, tutor_id, materia, descripcion, fecha_solicitud, hora_solicitud, estado) 
        VALUES (%(usuario_id)s, %(tutor_id)s, %(materia)s, %(descripcion)s, %(fecha_solicitud)s, %(hora_solicitud)s, 'pendiente');
        """
        return connectToMySQL("tutoriza").query_db(query, data)

    @classmethod
    def actualizar(cls, data):
        query = """
        UPDATE asesorias 
        SET materia=%(materia)s, descripcion=%(descripcion)s, fecha_solicitud=%(fecha_solicitud)s, 
            hora_solicitud=%(hora_solicitud)s, tutor_id=%(tutor_id)s, estado=%(estado)s, updated_at=NOW() 
        WHERE id=%(id)s;
        """
        return connectToMySQL("tutoriza").query_db(query, data)

    @classmethod
    def eliminar(cls, data):
        query = "DELETE FROM asesorias WHERE id = %(id)s;"
        return connectToMySQL("tutoriza").query_db(query, data)

    @classmethod
    def cambiar_estado(cls, data):
        query = "UPDATE asesorias SET estado=%(estado)s, updated_at=NOW() WHERE id=%(id)s;"
        return connectToMySQL("tutoriza").query_db(query, data)

    @staticmethod
    def validar_asesoria(asesoria):
        is_valid = True
        errors = []

        # Validar materia (máximo 50 caracteres)
        if len(asesoria['materia']) < 2:
            errors.append("La materia debe tener al menos 2 caracteres")
            is_valid = False
        elif len(asesoria['materia']) > 50:
            errors.append("La materia no puede tener más de 50 caracteres")
            is_valid = False

        # Validar descripción (máximo 50 caracteres)
        if len(asesoria['descripcion']) < 10:
            errors.append("La descripción debe tener al menos 10 caracteres")
            is_valid = False
        elif len(asesoria['descripcion']) > 50:
            errors.append("La descripción no puede tener más de 50 caracteres")
            is_valid = False

        # Validar fecha (mínimo 6 de octubre de 2024)
        try:
            fecha = datetime.strptime(asesoria['fecha_solicitud'], '%Y-%m-%d')
            fecha_minima = datetime(2024, 10, 6).date()
            fecha_actual = datetime.now().date()
            
            if fecha.date() < fecha_minima:
                errors.append("La fecha no puede ser anterior al 6 de octubre de 2024")
                is_valid = False
            elif fecha.date() < fecha_actual:
                errors.append("La fecha no puede ser anterior a hoy")
                is_valid = False
        except ValueError:
            errors.append("Formato de fecha inválido")
            is_valid = False

        # Validar hora (máximo 8 horas, formato INT)
        try:
            horas = int(asesoria['hora_solicitud'])
            
            if horas > 8:
                errors.append("Las horas no pueden ser más de 8")
                is_valid = False
            elif horas < 1:
                errors.append("Las horas deben ser al menos 1")
                is_valid = False
        except ValueError:
            errors.append("Las horas deben ser un número entero")
            is_valid = False

        # Validar que no se asigne como tutor a sí mismo
        if 'tutor_id' in asesoria and asesoria['tutor_id']:
            try:
                tutor_id = int(asesoria['tutor_id'])
                usuario_id = int(asesoria.get('usuario_id', 0))
                if tutor_id == usuario_id:
                    errors.append("No puedes ser tu propio tutor")
                    is_valid = False
            except (ValueError, TypeError):
                pass  # Si no se puede convertir, se manejará en otra validación

        return is_valid, errors

    @classmethod
    def obtener_tutores_disponibles(cls, usuario_actual_id):
        """Obtener todos los usuarios excepto el usuario actual para seleccionar como tutor"""
        query = """
        SELECT id, nombre, apellido, email 
        FROM usuarios 
        WHERE id != %(usuario_actual_id)s
        ORDER BY nombre, apellido;
        """
        data = {"usuario_actual_id": usuario_actual_id}
        return connectToMySQL("tutoriza").query_db(query, data)
