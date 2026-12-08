
from flask import Flask, render_template_string, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config["SECRET_KEY"] = "chave-temporaria-desenvolvimento"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///estoque.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


class Produto(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    quantidade_atual = db.Column(db.Integer, nullable=False)
    quantidade_minima = db.Column(db.Integer, nullable=False)
    data_validade = db.Column(db.Date, nullable=True)

class MovimentacaoEstoque(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    produto_id = db.Column(
        db.Integer,
        db.ForeignKey("produto.id"),
        nullable=False
    )
    tipo = db.Column(db.String(10), nullable=False)
    quantidade = db.Column(db.Integer, nullable=False)
    data_movimentacao = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        nullable=False
    )


PAGINA = """
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Estoque - Padaria Belém</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f5f1ed;
            margin: 0;
            padding: 30px;
            color: #333;
        }
        .container {
            max-width: 850px;
            margin: auto;
            background: white;
            padding: 30px;
            border-radius: 12px;
        }
        h1 { color: #873f32; }
        input, button {
            width: 100%;
            box-sizing: border-box;
            padding: 12px;
            margin: 7px 0 15px;
            border-radius: 6px;
            border: 1px solid #ccc;
        }
        button {
            background: #873f32;
            color: white;
            border: none;
            cursor: pointer;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 20px;
        }
        th, td {
            padding: 12px;
            border-bottom: 1px solid #ddd;
            text-align: left;
        }
        th { background: #f5e8e3; }
        .mensagem { padding: 10px; background: #e6f4e8; }
    </style>
</head>
<body>
<div class="container">
    <h1>Padaria Belém</h1>
    <p>Sistema de Controle de Estoque</p>

    <h2>Cadastrar produto</h2>

    {% with mensagens = get_flashed_messages() %}
      {% for mensagem in mensagens %}
        <p class="mensagem">{{ mensagem }}</p>
      {% endfor %}
    {% endwith %}

    <form method="POST">
        <label>Nome do produto</label>
        <input type="text" name="nome" required maxlength="100">

        <label>Quantidade inicial</label>
        <input type="number" name="quantidade" min="0" required>

        <label>Quantidade mínima</label>
        <input type="number" name="minima" min="0" required>

        <label>Data de validade</label>
        <input type="date" name="validade">

        <button type="submit">Cadastrar produto</button>
    </form>

<h2>Movimentar estoque</h2>

<form action="/movimentacao" method="POST">
    <label>Produto</label>
    <select name="produto_id" required>
        <option value="">Selecione um produto</option>
        {% for produto in produtos %}
        <option value="{{ produto.id }}">
            {{ produto.nome }} (Saldo: {{ produto.quantidade_atual }})
        </option>
        {% endfor %}
    </select>

    <label>Tipo de movimentação</label>
    <select name="tipo" required>
        <option value="entrada">Entrada</option>
        <option value="saida">Saída</option>
    </select>

    <label>Quantidade</label>
    <input type="number" name="quantidade" min="1" required>

    <button type="submit">Registrar movimentação</button>
</form>

    <h2>Produtos cadastrados</h2>
    <table>
        <tr>
            <th>Produto</th>
            <th>Quantidade</th>
            <th>Mínimo</th>
            <th>Validade</th>
        </tr>
        {% for produto in produtos %}
        <tr>
            <td>{{ produto.nome }}</td>
            <td>{{ produto.quantidade_atual }}</td>
            <td>{{ produto.quantidade_minima }}</td>
            <td>{{ produto.data_validade.strftime('%d/%m/%Y') if produto.data_validade else 'Não informada' }}</td>
        </tr>
        {% else %}
        <tr><td colspan="4">Nenhum produto cadastrado.</td></tr>
        {% endfor %}
    </table>
</div>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def inicio():
    if request.method == "POST":
        nome = request.form.get("nome", "").strip()

        try:
            quantidade = int(request.form.get("quantidade", ""))
            minima = int(request.form.get("minima", ""))
            validade_texto = request.form.get("validade", "")

            if not nome:
                raise ValueError("Informe o nome do produto.")

            if quantidade < 0 or minima < 0:
                raise ValueError("As quantidades não podem ser negativas.")

            validade = (
                datetime.strptime(validade_texto, "%Y-%m-%d").date()
                if validade_texto else None
            )

            produto = Produto(
                nome=nome,
                quantidade_atual=quantidade,
                quantidade_minima=minima,
                data_validade=validade
            )

            db.session.add(produto)
            db.session.commit()
            flash("Produto cadastrado com sucesso!")

        except ValueError as erro:
            db.session.rollback()
            flash(str(erro) or "Verifique os dados informados.")
        except Exception:
            db.session.rollback()
            flash("Não foi possível cadastrar o produto.")

        return redirect(url_for("inicio"))

    produtos = Produto.query.order_by(Produto.nome).all()
    return render_template_string(PAGINA, produtos=produtos)

@app.route("/movimentacao", methods=["POST"])
def movimentacao():
    try:
        produto_id = int(request.form.get("produto_id", ""))
        tipo = request.form.get("tipo", "")
        quantidade = int(request.form.get("quantidade", ""))

        produto = db.session.get(Produto, produto_id)

        if produto is None:
            raise ValueError("Produto não encontrado.")

        if tipo not in ("entrada", "saida"):
            raise ValueError("Tipo de movimentação inválido.")

        if quantidade <= 0:
            raise ValueError("A quantidade deve ser maior que zero.")

        if tipo == "saida" and quantidade > produto.quantidade_atual:
            raise ValueError("Estoque insuficiente para essa saída.")

        if tipo == "entrada":
            produto.quantidade_atual += quantidade
        else:
            produto.quantidade_atual -= quantidade

        registro = MovimentacaoEstoque(
            produto_id=produto.id,
            tipo=tipo,
            quantidade=quantidade
        )

        db.session.add(registro)
        db.session.commit()
        flash("Movimentação registrada com sucesso!")

    except ValueError as erro:
        db.session.rollback()
        flash(str(erro))
    except Exception:
        db.session.rollback()
        flash("Não foi possível registrar a movimentação.")

    return redirect(url_for("inicio"))


if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(host="0.0.0.0", port=5000, debug=True)
