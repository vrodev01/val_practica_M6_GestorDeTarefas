from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

# criamos a app Flask (servidor web)
app = Flask(__name__)
# confirguramos a database (SQLite) e onde vao estar or arquivo .db
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False # evita warnings

# db e o "ponte" entre Flask e a database
db = SQLAlchemy(app)

# Modelo: uma tarefa = uma fila de uma tabela
class Tarefa(db.Model):
    __tablename__ = 'tarefas'
    id = db.Column(db.Integer, primary_key=True) # id unico autoincremental
    conteudo = db.Column(db.String(200), nullable=False) # texto da tarefa
    feita = db.Column(db.Boolean, default=False) # feita ou nao

# criamos as tabelas se nao existirem
with app.app_context():
    db.create_all()

@app.route("/")
def home():
    # pedimos todas as tarefas a base de dados
    tarefas = Tarefa.query.all()
    # enviamos a lista ao HTML
    return render_template('index.html', lista_de_tarefas=tarefas)

@app.route("/criar-tarefa", methods=["POST"])
def criar():
    # lemos o que o usuario escreve no formulario (name="conteudo_tarefa")
    texto = request.form["conteudo_tarefa"]

    # criamos um objeto Tarefa e o salvamos
    nova = Tarefa(conteudo=texto, feita=False)
    db.session.add(nova)
    db.session.commit()

    # voltamos a home para ver a tarefa na lista
    return redirect(url_for('home'))


@app.route("/eliminar-tarefa/<int:id>")
def eliminar(id):
    # procuramos a tarefa pelo id
    tarefa = Tarefa.query.get_or_404(id) # se nao existir, devolve 404

    # a marcamos para apagar e confirmarmos na BD
    db.session.delete(tarefa)
    db.session.commit()

    # voltamos a home para ver a lista atualizada
    return redirect(url_for('home'))

@app.route("/tarefa-feita/<int:id>")
def feita(id):
    # procuramos a tarefa por id
    tarefa = Tarefa.query.get_or_404(id)

    # toggle: se for False pasa a True, y se for True pasa a False
    tarefa.feita = not tarefa.feita

    # salvamos o cambio
    db.session.commit()

    # voltamos a home
    return redirect(url_for('home'))

if __name__ == "__main__":
    app.run(debug=True)