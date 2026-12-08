# sistema-controle-estoque-padaria-belem
Sistema web para gerenciamento de produtos, entradas, saídas e alertas de estoque da Padaria Belém.

# Sistema de Controle de Estoque da Padaria Belém

## 1. Apresentação do projeto

O Sistema de Controle de Estoque da Padaria Belém é um projeto acadêmico desenvolvido na disciplina de Projeto de Software, do curso de Análise e Desenvolvimento de Sistemas.

A proposta consiste no desenvolvimento de uma aplicação web para auxiliar os funcionários da padaria no gerenciamento de produtos, no registro de entradas e saídas de mercadorias e no acompanhamento das quantidades disponíveis e dos prazos de validade.

## 2. Problema identificado

A padaria apresenta dificuldades no controle de estoque, realizado principalmente por acompanhamento visual e sem um sistema informatizado para registrar as movimentações de mercadorias.

Essa situação dificulta o acompanhamento das quantidades disponíveis e dos prazos de validade, podendo ocasionar perdas de produtos e desperdício de alimentos.

## 3. Objetivo

Desenvolver um sistema web simples e acessível que contribua para organizar o controle de estoque, facilitar o registro das movimentações e identificar produtos próximos do vencimento ou com quantidade abaixo do mínimo estabelecido.

## 4. Funcionalidades previstas

- Login e autenticação de funcionários.
- Cadastro de produtos.
- Registro de entradas e saídas de mercadorias.
- Consulta das quantidades disponíveis.
- Identificação de produtos próximos do vencimento.
- Alertas de estoque mínimo.

## 5. Tecnologias previstas

- Python 3.12.
- Flask 3.x.
- HTML, CSS e Bootstrap 5.3.
- Flask-SQLAlchemy.
- Flask-Login.
- PostgreSQL 16 ou superior.
- Pytest para testes automatizados.
- Git e GitHub para controle de versão.

## 6. Arquitetura do sistema

O projeto utilizará uma arquitetura monolítica em camadas, organizada em:

- **Camada de apresentação:** interface utilizada pelos funcionários.
- **Camada de lógica de negócio:** processamento e validação das operações de estoque.
- **Camada de persistência:** armazenamento e consulta dos dados no banco de dados.

## 7. Público-alvo

O público-alvo direto é formado pelos funcionários e responsáveis pelo estoque da Padaria Belém. Indiretamente, os proprietários e clientes poderão ser beneficiados pela melhoria da organização e pela redução de perdas de mercadorias.

## 8. Desenvolvimento

O sistema está em fase de implementação, seguindo as etapas de planejamento, desenvolvimento, testes automatizados, controle de versão e validação com representantes da comunidade.

## 9. Objetivo de desenvolvimento sustentável

O projeto está relacionado ao Objetivo de Desenvolvimento Sustentável 12 (ODS 12) — Consumo e Produção Responsáveis, especialmente à meta 12.3, que busca reduzir perdas e desperdício de alimentos.

## 10. Funcionalidades implementadas e testes realizados

O sistema possui as seguintes funcionalidades implementadas:

- Cadastro de produtos com nome, quantidade inicial, quantidade mínima e data de validade.
- Registro de entradas de produtos no estoque.
- Registro de saídas de produtos do estoque.
- Atualização automática das quantidades após as movimentações.
- Validação para impedir saídas superiores à quantidade disponível.

### Testes manuais realizados

Foram realizados testes para verificar o funcionamento das principais operações:

1. Cadastro de produtos e exibição na listagem.
2. Entrada de mercadorias e atualização do saldo.
3. Saída de mercadorias e atualização do saldo.
4. Tentativa de saída superior à quantidade disponível, verificando o bloqueio da operação.

Os testes realizados demonstraram o funcionamento das operações verificadas durante o desenvolvimento.

## 11. Revisão técnica do projeto

### Arquitetura e organização

A aplicação utiliza Flask com SQLAlchemy para organizar as rotas, as regras de negócio e a persistência dos dados. A estrutura foi mantida em uma aplicação monolítica, adequada ao escopo do MVP e ao desenvolvimento acadêmico.

### Segurança e validação

Foram incluídas validações para impedir movimentações inválidas, como saídas superiores à quantidade disponível. O sistema também utiliza consultas por meio do SQLAlchemy e tratamento de exceções para evitar inconsistências durante as operações no banco de dados.

### Melhorias futuras

Como evolução, recomenda-se separar as funcionalidades em módulos, aprimorar o controle de acesso dos usuários e ampliar os testes automatizados.