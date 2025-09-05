from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import enum

db = SQLAlchemy()

# Definir a classe Enum para os status
class StatusChamado(enum.Enum):
    ABERTO = "aberto"
    EM_ANDAMENTO = "em_andamento"
    PAUSADO = "pausado"
    FINALIZADO = "finalizado"

class Chamado(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    descricao = db.Column(db.Text, nullable=False)
    data_criacao = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.Enum(StatusChamado), nullable=False, default=StatusChamado.ABERTO)
    data_atualizacao = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuario.id'), nullable=False)
    usuario = db.relationship('Usuario', backref=db.backref('chamados', lazy=True))