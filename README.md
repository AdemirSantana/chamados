Projeto Chamados
Sistema Flask para gerenciar chamados, com login de usuários e CRUD de chamados. Usa SQLite como banco de dados e Bootstrap 3.4.1 para estilização.
Passos para Configurar e Rodar

Criar Ambiente VirtualNo diretório do projeto, crie um ambiente virtual:
python -m venv venv


Ativar Ambiente Virtual  

Windows:venv\Scripts\activate


Linux/MacOS:source venv/bin/activate




Instalar DependênciasInstale as dependências listadas em requirements.txt:
pip install -r requirements.txt


Criar Banco de DadosCrie as tabelas no SQLite:
from app import app, db
with app.app_context():
    db.create_all()


Rodar a AplicaçãoInicie o servidor Flask:
python app.py


AcessarAbra http://127.0.0.1:5000 no navegador. Registre-se em /register e faça login em /login.

Desativar AmbienteApós usar, desative o ambiente virtual:
deactivate



Notas

Substitua 'your-secret-key' em app.py por uma chave segura.
O banco de dados (chamados.db) será criado na raiz do projeto.
