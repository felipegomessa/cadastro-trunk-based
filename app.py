"""API de Cadastro — núcleo da aplicação fictícia (Cenário Trunk-Based)."""

# Funcionalidades entregues (cada feature curta adiciona um item aqui).
FEATURES = [
    "cadastro",
]

usuarios = {}


def cadastrar(nome, email):
    if not nome or not email:
        raise ValueError("nome e email são obrigatórios")
    usuarios[email] = {"nome": nome, "email": email}
    return usuarios[email]
