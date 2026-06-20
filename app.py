"""API de Cadastro — núcleo da aplicação fictícia (Cenário Trunk-Based)."""

# Funcionalidades entregues (cada feature curta adiciona um item aqui).
FEATURES = [
    "cadastro",
    "validacao-email",
    "listar-usuarios",
    "contagem",
]

usuarios = {}


def cadastrar(nome, email):
    if not nome or not email:
        raise ValueError("nome e email são obrigatórios")
    if not validar_email(email):
        raise ValueError("email inválido")
    usuarios[email] = {"nome": nome, "email": email}
    return usuarios[email]


def validar_email(email):
    """Valida o formato básico do email."""
    return "@" in email and "." in email.split("@")[-1]


def listar():
    """Retorna todos os usuários cadastrados."""
    return list(usuarios.values())


def total():
    """Retorna a quantidade de usuários cadastrados."""
    return len(usuarios)
