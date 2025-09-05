from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key'  # Replace with a secure key
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///chamados.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# User Model
class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False)

# Chamado Model
class Chamado(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    descricao = db.Column(db.Text, nullable=False)
    data_criacao = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20), nullable=False, default='aberto')
    data_atualizacao = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuario.id'), nullable=False)
    usuario = db.relationship('Usuario', backref=db.backref('chamados', lazy=True))

# Create database
with app.app_context():
    db.create_all()

@app.route('/')
def home():
    if 'nome' in session:
        chamados = Chamado.query.filter_by(usuario_id=session['user_id']).all()
        return render_template('home.html', chamados=chamados)
    return render_template('home.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        user = Usuario.query.filter_by(email=email).first()
        if user and check_password_hash(user.password, password):
            session['nome'] = user.nome
            session['user_id'] = user.id
            flash('Login successful!', 'success')
            return redirect(url_for('home'))
        flash('Invalid email or password', 'danger')
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        nome = request.form['nome']
        email = request.form['email']
        password = generate_password_hash(request.form['password'], method='pbkdf2:sha256')
        user = Usuario(nome=nome, email=email, password=password)
        db.session.add(user)
        db.session.commit()
        flash('Registration successful! Please login.', 'success')
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.pop('nome', None)
    session.pop('user_id', None)
    flash('You have been logged out.', 'info')
    return redirect(url_for('home'))

@app.route('/add', methods=['GET', 'POST'])
def add_chamado():
    if 'nome' not in session:
        flash('Please login to add a chamado.', 'danger')
        return redirect(url_for('login'))
    if request.method == 'POST':
        titulo = request.form['titulo']
        descricao = request.form['descricao']
        status = request.form['status']
        chamado = Chamado(titulo=titulo, descricao=descricao, status=status, usuario_id=session['user_id'])
        db.session.add(chamado)
        db.session.commit()
        flash('Chamado added successfully!', 'success')
        return redirect(url_for('home'))
    return render_template('add_chamado.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_chamado(id):
    if 'nome' not in session:
        flash('Please login to edit a chamado.', 'danger')
        return redirect(url_for('login'))
    chamado = Chamado.query.get_or_404(id)
    if chamado.usuario_id != session['user_id']:
        flash('You can only edit your own chamados.', 'danger')
        return redirect(url_for('home'))
    if request.method == 'POST':
        chamado.titulo = request.form['titulo']
        chamado.descricao = request.form['descricao']
        chamado.status = request.form['status']
        db.session.commit()
        flash('Chamado updated successfully!', 'success')
        return redirect(url_for('home'))
    return render_template('edit_chamado.html', chamado=chamado)

@app.route('/delete/<int:id>')
def delete_chamado(id):
    if 'nome' not in session:
        flash('Please login to delete a chamado.', 'danger')
        return redirect(url_for('login'))
    chamado = Chamado.query.get_or_404(id)
    if chamado.usuario_id != session['user_id']:
        flash('You can only delete your own chamados.', 'danger')
        return redirect(url_for('home'))
    db.session.delete(chamado)
    db.session.commit()
    flash('Chamado deleted successfully!', 'success')
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)