from flask import Flask, render_template, abort

app = Flask(__name__)

PARTES = {
    1: {
        "numero": 1,
        "titulo": "Phantom Blood",
        "protagonista": "Jonathan Joestar",
        "ano": "1880",
        "descricao": (
            "A primeira parte se passa na Inglaterra vitoriana e acompanha a origem "
            "do conflito entre os Joestar e Dio Brando. Após ser adotado pela família "
            "Joestar, Dio busca destruir Jonathan e dominar o mundo usando a máscara de "
            "pedra, que transforma humanos em vampiros. Jonathan aprende a técnica do "
            "Hamon (Ripple) com o mestre Zeppeli para combater Dio e seus zumbis. É uma "
            "história de honra, coragem e o início de toda a saga Joestar."
        ),
    },
    2: {
        "numero": 2,
        "titulo": "Battle Tendency",
        "protagonista": "Joseph Joestar",
        "ano": "1938",
        "descricao": (
            "A Segunda Guerra Mundial se aproxima e Joseph Joestar, neto de Jonathan, "
            "precisa enfrentar os Homens Pilar, antigos seres poderosos que criaram a "
            "máscara de pedra. Com seu carisma, astúcia e domínio do Hamon, Joseph viaja "
            "ao lado de Caesar Zeppeli e da mestra Lisa Lisa para impedir que Kars e os "
            "Homens Pilar se tornem seres perfeitos. Conhecida pelo humor e pela "
            "personalidade marcante do protagonista."
        ),
    },
    3: {
        "numero": 3,
        "titulo": "Stardust Crusaders",
        "protagonista": "Jotaro Kujo",
        "ano": "1989",
        "descricao": (
            "A parte mais icônica introduz os Stands, manifestações de poder em forma "
            "física. Jotaro Kujo, neto de Joseph, parte em uma viagem de 50 dias do "
            "Japão ao Egito para salvar sua mãe Holly e derrotar Dio, que retornou do "
            "fundo do oceano. Acompanhado por Avdol, Kakyoin, Polnareff e Joseph, Jotaro "
            "enfrenta diversos usuários de Stand enviados por Dio. Aqui nasce o lendário "
            "Stand Star Platinum."
        ),
    },
    4: {
        "numero": 4,
        "titulo": "Diamond is Unbreakable",
        "protagonista": "Josuke Higashikata",
        "ano": "1999",
        "descricao": (
            "Ambientada na pacata cidade de Morioh, a quarta parte acompanha Josuke "
            "Higashikata, filho ilegítimo de Joseph, e seus amigos na investigação de "
            "usuários de Stand locais. A história mistura mistério, vida cotidiana e "
            "suspense até o confronto com o assassino em série Yoshikage Kira, que "
            "esconde uma identidade perigosa por trás de uma vida comum. Tom mais leve "
            "e cheio de carisma."
        ),
    },
    5: {
        "numero": 5,
        "titulo": "Vento Aureo",
        "protagonista": "Giorno Giovanna",
        "ano": "2001",
        "descricao": (
            "Na Itália, Giorno Giovanna, filho de Dio, sonha em se tornar um chefe "
            "máfioso para limpar a máfia e proteger os inocentes. Ele se infiltra na "
            "gangue Passione ao lado de Bucciarati e seus companheiros, enfrentando o "
            "chefe da máfia, Diavolo. Com o poder do Stand Gold Experience, Giorno "
            "busca mudar o submundo italiano. Conhecida pelas batalhas táticas e pelo "
            "famoso 'Giorno's Theme'."
        ),
    },
    6: {
        "numero": 6,
        "titulo": "Stone Ocean",
        "protagonista": "Jolyne Cujoh",
        "ano": "2011",
        "descricao": (
            "Jolyne Cujoh, filha de Jotaro, é injustamente presa na prisão de Green "
            "Dolphin Street, na Flórida. Lá ela desperta seu Stand Stone Free e "
            "descobre uma conspiração liderada pelo padre Enrico Pucci, discípulo de "
            "Dio, que busca alcançar o 'Céu'. Jolyne e seus aliados precisam impedir "
            "que Pucci reescreva o universo. Uma parte intensa, com reviravoltas "
            "cosmológicas e o legado da família Joestar em jogo."
        ),
    },
    7: {
        "numero": 7,
        "titulo": "Steel Ball Run",
        "protagonista": "Johnny Joestar",
        "ano": "1890",
        "descricao": (
            "Considerada por muitos a melhor parte, é uma corrida a cavalo cruzando os "
            "Estados Unidos em 1890. Johnny Joestar, um ex-jockey paraplégico, se une "
            "ao misterioso Gyro Zeppeli para vencer a corrida Steel Ball Run e "
            "recuperar sua capacidade de andar. A viagem revela conspirações "
            "políticas, o poder das relíquias sagradas e o surgimento de Stands. "
            "Narrativa madura, emocional e épica."
        ),
    },
    8: {
        "numero": 8,
        "titulo": "Jojolion",
        "protagonista": "Josuke (Gappy)",
        "ano": "2011",
        "descricao": (
            "Ambientada em uma linha temporal alternativa na cidade de Morioh, a "
            "oitava parte acompanha um amnésico encontrado sem memória nem identidade "
            "pela família Higashikata, que o chama de Josuke. Ele descobre poderes "
            "estranhos ligados a uma fruta sagrada e investiga os mistérios da cidade, "
            "da família e de sua própria origem. Uma história de identidade, "
            "mistério e sobrevivência."
        ),
    },
}

STANDS = [
    {"num": 1, "nome": "Star Platinum", "usuario": "Jotaro Kujo", "poder": "Velocidade / Precisão"},
    {"num": 2, "nome": "Crazy Diamond", "usuario": "Josuke Higashikata", "poder": "Restauração"},
    {"num": 3, "nome": "Gold Experience", "usuario": "Giorno Giovanna", "poder": "Criação de vida"},
    {"num": 4, "nome": "Stone Free", "usuario": "Jolyne Cujoh", "poder": "Desenrolar / Fios"},
    {"num": 5, "nome": "The World", "usuario": "Dio Brando", "poder": "Parar o tempo"},
    {"num": 6, "nome": "Killer Queen", "usuario": "Yoshikage Kira", "poder": "Explosão"},
    {"num": 7, "nome": "King Crimson", "usuario": "Diavolo", "poder": "Apagar tempo"},
    {"num": 8, "nome": "Tusk", "usuario": "Johnny Joestar", "poder": "Unhas rotativas"},
    {"num": 9, "nome": "Hermit Purple", "usuario": "Joseph Joestar", "poder": "Vidência / Vinhas"},
    {"num": 10, "nome": "Silver Chariot", "usuario": "Polnareff", "poder": "Esgrima"},
    {"num": 11, "nome": "Magician's Red", "usuario": "Avdol", "poder": "Fogo"},
    {"num": 12, "nome": "Hierophant Green", "usuario": "Kakyoin", "poder": "Tentáculos"},
]

PERSONAGENS = [
    {"iniciais": "JJ", "nome": "Jonathan Joestar", "papel": "Parte 1 — Phantom Blood", "img": "https://i.pinimg.com/1200x/34/21/23/342123eaa737cb792ce4ba32b3600156.jpg"},
    {"iniciais": "JoJ", "nome": "Joseph Joestar", "papel": "Parte 2 — Battle Tendency", "img": "https://i.pinimg.com/1200x/85/1a/96/851a96dbe0f36f1a64170f6c9236188c.jpg"},
    {"iniciais": "JK", "nome": "Jotaro Kujo", "papel": "Parte 3 — Stardust Crusaders", "img": "https://i.pinimg.com/736x/b0/09/6c/b0096cbec2a4c2fe58feb76a59d5b11f.jpg"},
    {"iniciais": "JH", "nome": "Josuke Higashikata", "papel": "Parte 4 — Diamond is Unbreakable", "img": "https://i.pinimg.com/1200x/5e/50/71/5e50713295f639d5023c42581ccc7c42.jpg"},
    {"iniciais": "GG", "nome": "Giorno Giovanna", "papel": "Parte 5 — Vento Aureo", "img": "https://i.pinimg.com/736x/a4/0f/fc/a40ffc53e604afebb28ae92544dc4b12.jpg"},
    {"iniciais": "JC", "nome": "Jolyne Cujoh", "papel": "Parte 6 — Stone Ocean", "img": "https://i.pinimg.com/736x/f0/b6/02/f0b6022e8c2bded6ba746f7b916fcf10.jpg"},
    {"iniciais": "JJ", "nome": "Johnny Joestar", "papel": "Parte 7 — Steel Ball Run", "img": "https://i.pinimg.com/736x/22/42/9e/22429e61e6a5b513fa76368c09313f29.jpg"},
    {"iniciais": "GJ", "nome": "Josuke (Gappy)", "papel": "Parte 8 — Jojolion", "img": "https://i.pinimg.com/736x/45/43/36/45433624312219de4fee4a682fe1e988.jpg"},
]

VILOES = [
    {"iniciais": "DB", "nome": "Dio Brando", "papel": "Parte 1 & 3 — O inimigo eterno", "img": "https://i.pinimg.com/736x/13/6c/09/136c090ce9e0934b5ff70890d2172ab1.jpg"},
    {"iniciais": "Ka", "nome": "Kars", "papel": "Parte 2 — Homem Pilar", "img": "https://i.pinimg.com/736x/ae/18/cb/ae18cbf36c21a1df5a372d805818e176.jpg"},
    {"iniciais": "YK", "nome": "Yoshikage Kira", "papel": "Parte 4 — Assassino em série", "img": "https://i.pinimg.com/736x/6f/ab/d8/6fabd8b3e25d7c45c16de570fa8570f5.jpg"},
    {"iniciais": "Di", "nome": "Diavolo", "papel": "Parte 5 — Chefe da Passione", "img": "https://i.pinimg.com/736x/27/8f/21/278f215997faa3974672988280fcd7ca.jpg"},
    {"iniciais": "EP", "nome": "Enrico Pucci", "papel": "Parte 6 — O padre", "img": "https://i.pinimg.com/1200x/77/4b/81/774b81203ae1360893871e72b1ff9d7c.jpg"},
    {"iniciais": "FV", "nome": "Funny Valentine", "papel": "Parte 7 — Presidente", "img": "https://i.pinimg.com/736x/68/26/b3/6826b35f8f8c4e8049532d37e66af7ae.jpg"},
]


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/partes")
def partes():
    return render_template("partes.html")


@app.route("/partes/<int:numero>")
def parte(numero):
    parte = PARTES.get(numero)
    if parte is None:
        abort(404)
    return render_template("parte.html", parte=parte)


@app.route("/stands")
def stands():
    return render_template("stands.html", stands=STANDS)


@app.route("/personagens")
def personagens():
    return render_template("personagens.html", personagens=PERSONAGENS, viloes=VILOES)


@app.route("/sobre")
def sobre():
    return render_template("sobre.html")


if __name__ == "__main__":
    app.run(debug=True)