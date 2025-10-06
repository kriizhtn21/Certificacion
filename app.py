from flask import Flask, render_template, request, redirect, session, flash
from base.config.mysqlconnection import connectToMySQL
from base.models.usuarios_models import Usuario
from base.models.asesorias_models import Asesoria
import bcrypt

app = Flask(__name__, template_folder='base/templates', static_folder='base/static')
app.secret_key = "tu_clave_secreta_aqui"

# Configuración de la base de datos
DB = "tutoriza"

@app.route('/')
def index():
    """Página principal con login y registro"""
    return render_template('index.html')

@app.route('/registro', methods=['POST'])
def registro():
    """Procesar registro de usuario"""
    is_valid, errors = Usuario.validar_registro(request.form)
    if not is_valid:
        for error in errors:
            flash(error, "error")
        return redirect('/')
    
    # Verificar si el email ya existe
    if Usuario.obtener_por_email(request.form['email']):
        flash("El email ya está registrado", "error")
        return redirect('/')
    
    # Crear hash de la contraseña
    password_hash = bcrypt.hashpw(request.form['password'].encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    
    # Datos del usuario
    data = {
        'nombre': request.form['nombre'],
        'apellido': request.form['apellido'],
        'email': request.form['email'],
        'password': password_hash
    }
    
    # Crear usuario
    usuario_id = Usuario.crear(data)
    if usuario_id:
        session['usuario_id'] = usuario_id
        flash("Registro exitoso", "success")
        return redirect('/dashboard')
    else:
        flash("Error al crear la cuenta", "error")
        return redirect('/')

@app.route('/login', methods=['POST'])
def login():
    """Procesar login de usuario"""
    is_valid, errors = Usuario.validar_login(request.form)
    if not is_valid:
        for error in errors:
            flash(error, "error")
        return redirect('/')
    
    usuario = Usuario.obtener_por_email(request.form['email'])
    if usuario and bcrypt.checkpw(request.form['password'].encode('utf-8'), usuario['password']):
        session['usuario_id'] = usuario['id']
        flash("Inicio de sesión exitoso", "success")
        return redirect('/dashboard')
    else:
        flash("Email o contraseña incorrectos", "error")
        return redirect('/')

@app.route('/dashboard')
def dashboard():
    """Dashboard principal después del login"""
    if 'usuario_id' not in session:
        return redirect('/')
    
    usuario = Usuario.obtener_por_id_simple(session['usuario_id'])
    asesorias = Asesoria.obtener_todas()
    
    return render_template('dashboard.html', usuario=usuario, asesorias=asesorias)

@app.route('/logout')
def logout():
    """Cerrar sesión"""
    session.clear()
    flash("Sesión cerrada exitosamente", "success")
    return redirect('/')

@app.route('/asesorias')
def asesorias():
    """Página de asesorías"""
    if 'usuario_id' not in session:
        return redirect('/')
    
    usuario = Usuario.obtener_por_id_simple(session['usuario_id'])
    asesorias = Asesoria.obtener_todas()
    
    return render_template('asesorias.html', usuario=usuario, asesorias=asesorias)

@app.route('/solicitar_asesoria')
def mostrar_formulario_asesoria():
    """Mostrar formulario para solicitar asesoría"""
    if 'usuario_id' not in session:
        return redirect('/')
    
    usuario = Usuario.obtener_por_id_simple(session['usuario_id'])
    tutores = Asesoria.obtener_tutores_disponibles(session['usuario_id'])
    return render_template('solicitar_asesoria.html', usuario=usuario, tutores=tutores)

@app.route('/solicitar_asesoria', methods=['POST'])
def solicitar_asesoria():
    """Solicitar una nueva asesoría"""
    if 'usuario_id' not in session:
        return redirect('/')
    
    # Validar los datos
    form_data = request.form.to_dict()
    form_data['usuario_id'] = session['usuario_id']
    is_valid, errors = Asesoria.validar_asesoria(form_data)
    if not is_valid:
        for error in errors:
            flash(error, "error")
        return redirect('/solicitar_asesoria')
    
    data = {
        'usuario_id': session['usuario_id'],
        'tutor_id': request.form.get('tutor_id') if request.form.get('tutor_id') else None,
        'materia': request.form['materia'],
        'descripcion': request.form['descripcion'],
        'fecha_solicitud': request.form['fecha_solicitud'],
        'hora_solicitud': request.form['hora_solicitud']
    }
    
    if Asesoria.crear(data):
        flash("Asesoría solicitada exitosamente", "success")
        return redirect('/dashboard')
    else:
        flash("Error al solicitar la asesoría", "error")
        return redirect('/solicitar_asesoria')

@app.route('/ver_asesoria/<int:asesoria_id>')
def ver_asesoria(asesoria_id):
    """Ver detalles de una asesoría"""
    if 'usuario_id' not in session:
        return redirect('/')
    
    asesoria = Asesoria.obtener_por_id({'id': asesoria_id})
    if not asesoria:
        flash("Asesoría no encontrada", "error")
        return redirect('/dashboard')
    
    return render_template('ver_asesoria.html', asesoria=asesoria)

@app.route('/editar_asesoria/<int:asesoria_id>')
def editar_asesoria(asesoria_id):
    """Mostrar formulario de edición de asesoría"""
    if 'usuario_id' not in session:
        return redirect('/')
    
    asesoria = Asesoria.obtener_por_id({'id': asesoria_id})
    if not asesoria:
        flash("Asesoría no encontrada", "error")
        return redirect('/dashboard')
    
    # Verificar que el usuario es el creador de la asesoría
    if asesoria['usuario_id'] != session['usuario_id']:
        flash("No tienes permisos para editar esta asesoría", "error")
        return redirect('/dashboard')
    
    tutores = Asesoria.obtener_tutores_disponibles(session['usuario_id'])
    return render_template('editar_asesoria.html', asesoria=asesoria, tutores=tutores)

@app.route('/actualizar_asesoria/<int:asesoria_id>', methods=['POST'])
def actualizar_asesoria(asesoria_id):
    """Actualizar una asesoría"""
    if 'usuario_id' not in session:
        return redirect('/')
    
    asesoria = Asesoria.obtener_por_id({'id': asesoria_id})
    if not asesoria:
        flash("Asesoría no encontrada", "error")
        return redirect('/dashboard')
    
    # Verificar que el usuario es el creador de la asesoría
    if asesoria['usuario_id'] != session['usuario_id']:
        flash("No tienes permisos para editar esta asesoría", "error")
        return redirect('/dashboard')
    
    # Validar los datos
    form_data = request.form.to_dict()
    form_data['usuario_id'] = session['usuario_id']
    is_valid, errors = Asesoria.validar_asesoria(form_data)
    if not is_valid:
        for error in errors:
            flash(error, "error")
        return redirect(f'/editar_asesoria/{asesoria_id}')
    
    data = {
        'id': asesoria_id,
        'materia': request.form['materia'],
        'descripcion': request.form['descripcion'],
        'fecha_solicitud': request.form['fecha_solicitud'],
        'hora_solicitud': request.form['hora_solicitud'],
        'tutor_id': request.form.get('tutor_id') if request.form.get('tutor_id') else None,
        'estado': request.form.get('estado', 'pendiente')
    }
    
    if Asesoria.actualizar(data):
        flash("Asesoría actualizada exitosamente", "success")
        return redirect(f'/ver_asesoria/{asesoria_id}')
    else:
        flash("Error al actualizar la asesoría", "error")
        return redirect(f'/editar_asesoria/{asesoria_id}')

@app.route('/borrar_asesoria/<int:asesoria_id>', methods=['POST'])
def borrar_asesoria(asesoria_id):
    """Borrar una asesoría"""
    if 'usuario_id' not in session:
        return redirect('/')
    
    asesoria = Asesoria.obtener_por_id({'id': asesoria_id})
    if not asesoria:
        flash("Asesoría no encontrada", "error")
        return redirect('/dashboard')
    
    # Verificar que el usuario es el creador de la asesoría
    if asesoria['usuario_id'] != session['usuario_id']:
        flash("No tienes permisos para borrar esta asesoría", "error")
        return redirect('/dashboard')
    
    if Asesoria.eliminar({'id': asesoria_id}):
        flash("Asesoría borrada exitosamente", "success")
    else:
        flash("Error al borrar la asesoría", "error")
    
    return redirect('/dashboard')

if __name__ == "__main__":
    app.run(debug=True)
