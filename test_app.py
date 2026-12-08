
import pytest

from app import app, db, Produto, MovimentacaoEstoque


@pytest.fixture
def cliente():
    app.config.update(
        TESTING=True,
        SQLALCHEMY_DATABASE_URI="sqlite:///:memory:",
        WTF_CSRF_ENABLED=False
    )

    with app.app_context():
        db.create_all()

        with app.test_client() as cliente:
            yield cliente

        db.session.remove()
        db.drop_all()


def criar_produto():
    produto = Produto(
        nome="Café em pó",
        quantidade_atual=10,
        quantidade_minima=5
    )
    db.session.add(produto)
    db.session.commit()
    return produto


def test_pagina_inicial(cliente):
    resposta = cliente.get("/")
    assert resposta.status_code == 200


def test_cadastrar_produto(cliente):
    resposta = cliente.post("/", data={
        "nome": "Arroz",
        "quantidade": "20",
        "minima": "5",
        "validade": "2026-12-20"
    })

    assert resposta.status_code == 302

    produto = Produto.query.filter_by(nome="Arroz").first()
    assert produto is not None
    assert produto.quantidade_atual == 20


def test_rejeitar_quantidade_negativa(cliente):
    cliente.post("/", data={
        "nome": "Feijão",
        "quantidade": "-5",
        "minima": "2",
        "validade": ""
    })

    produto = Produto.query.filter_by(nome="Feijão").first()
    assert produto is None


def test_registrar_entrada(cliente):
    produto = criar_produto()

    cliente.post("/movimentacao", data={
        "produto_id": str(produto.id),
        "tipo": "entrada",
        "quantidade": "5"
    })

    produto_atualizado = db.session.get(Produto, produto.id)
    assert produto_atualizado.quantidade_atual == 15


def test_registrar_saida(cliente):
    produto = criar_produto()

    cliente.post("/movimentacao", data={
        "produto_id": str(produto.id),
        "tipo": "saida",
        "quantidade": "4"
    })

    produto_atualizado = db.session.get(Produto, produto.id)
    assert produto_atualizado.quantidade_atual == 6


def test_bloquear_saida_maior_que_estoque(cliente):
    produto = criar_produto()

    cliente.post("/movimentacao", data={
        "produto_id": str(produto.id),
        "tipo": "saida",
        "quantidade": "15"
    })

    produto_atualizado = db.session.get(Produto, produto.id)
    assert produto_atualizado.quantidade_atual == 10

    movimentacao = MovimentacaoEstoque.query.first()
    assert movimentacao is None
