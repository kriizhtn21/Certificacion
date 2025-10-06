from base.config.mysqlconnection import connectToMySQL
import re

class Usuario:
    def __init__(self, data):
        self.id = data['id']
        self.nombre = data['nombre']
        self.apellido = data['apellido']
        self.email = data['email']
        self.password = data['password']
        self.created_at = data['created_at']
        self.updated_at = data['updated_at']

    @classmethod
    def obtener_todos(cls):
        query = "SELECT * FROM usuarios;"
        resultados = connectToMySQL("tutoriza").query_db(query)
        usuarios = []
        for usuario in resultados:
            usuarios.append(cls(usuario))
        return usuarios

    @classmethod
    def obtener_por_id(cls, data):
        query = "SELECT * FROM usuarios WHERE id = %(id)s;"
        resultado = connectToMySQL("tutoriza").query_db(query, data)
        if resultado:
            return resultado[0]
        return None

    @classmethod
    def obtener_por_id_simple(cls, id):
        query = "SELECT * FROM usuarios WHERE id = %(id)s;"
        data = {"id": id}
        resultado = connectToMySQL("tutoriza").query_db(query, data)
        if resultado:
            return resultado[0]
        return None

    @classmethod
    def obtener_por_email(cls, email):
        query = "SELECT * FROM usuarios WHERE email = %(email)s;"
        data = {"email": email}
        resultado = connectToMySQL("tutoriza").query_db(query, data)
        if resultado:
            return resultado[0]
        return None

    @classmethod
    def crear(cls, data):
        query = "INSERT INTO usuarios (nombre, apellido, email, password) VALUES (%(nombre)s, %(apellido)s, %(email)s, %(password)s);"
        return connectToMySQL("tutoriza").query_db(query, data)

    @classmethod
    def actualizar(cls, data):
        query = "UPDATE usuarios SET nombre=%(nombre)s, apellido=%(apellido)s, email=%(email)s, updated_at=NOW() WHERE id=%(id)s;"
        return connectToMySQL("tutoriza").query_db(query, data)

    @classmethod
    def eliminar(cls, data):
        query = "DELETE FROM usuarios WHERE id = %(id)s;"
        return connectToMySQL("tutoriza").query_db(query, data)

    @staticmethod
    def validar_registro(usuario):
        is_valid = True
        errors = []

        # Validar nombre
        if len(usuario['nombre']) < 2:
            errors.append("El nombre debe tener al menos 2 caracteres")
            is_valid = False
        if not usuario['nombre'].isalpha():
            errors.append("El nombre solo puede contener letras")
            is_valid = False

        # Validar apellido
        if len(usuario['apellido']) < 2:
            errors.append("El apellido debe tener al menos 2 caracteres")
            is_valid = False
        if not usuario['apellido'].isalpha():
            errors.append("El apellido solo puede contener letras")
            is_valid = False

        # Validar email
        EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9.+_-]+@[a-zA-Z0-9._-]+\.[a-zA-Z]+$')
        if not EMAIL_REGEX.match(usuario['email']):
            errors.append("Email inválido")
            is_valid = False

        # Validar contraseña
        if len(usuario['password']) < 8:
            errors.append("La contraseña debe tener al menos 8 caracteres")
            is_valid = False

        # Validar confirmación de contraseña
        if usuario['password'] != usuario['confirm_password']:
            errors.append("Las contraseñas no coinciden")
            is_valid = False

        return is_valid, errors

    @staticmethod
    def validar_login(usuario):
        is_valid = True
        errors = []

        # Validar email
        EMAIL_REGEX = re.compile(r'^[a-zA-Z0-9.+_-]+@[a-zA-Z0-9._-]+\.[a-zA-Z]+$')
        if not EMAIL_REGEX.match(usuario['email']):
            errors.append("Email inválido")
            is_valid = False

        # Validar contraseña
        if len(usuario['password']) < 1:
            errors.append("La contraseña es requerida")
            is_valid = False

        return is_valid, errors
