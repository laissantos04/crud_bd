from pymongo import MongoClient
from datetime import datetime
from bson import ObjectId

MG_URI = "mongodb://professor:professor@13.218.164.206:27017"
client = MongoClient(MG_URI)

db = client["db_atv"]
usuarios = db["usuarios"]
foruns = db["foruns"]
topicos = db["topicos"]

# ---- Usuário ----
def inserir_usuario():
    nome = input("Nome: ")
    email = input("Email: ")
    senha = input("Senha: ")
    data_nasc = input("Data de nascimento (YYYY-MM-DD): ")

    usuarios.insert_one({
        "nome": nome,
        "email": email,
        "senha": senha,
        "data_nascimento": datetime.strptime(data_nasc, "%Y-%m-%d"),
        "data_cadastro": datetime.today(),
        "ultimo_login": datetime.today()
    })
    print("[✓] Usuário inserido")

def consultar_usuarios():
    for u in db.usuarios.find():
        print(u)

def atualizar_usuario():
    email = input("Email do usuário que deseja atualizar: ")
    novo_nome = input("Novo nome: ")

    db.usuarios.update_one({"email": email}, {"$set":{"nome":novo_nome}})
    print("[✓] Usuário atualizado")

def deletar_usuario():
    email = input("Email do usuário que deseja deletar: ")

    db.usuarios.delete_one({"email": email})
    print("[✓] Usuário deletado")

# ---- Forum ----
def inserir_forum() :
    idUser = input("Id do usuario criador: ")
    nome_for = input("Nome do forum: ")
    descricao_for = input("Descricao do forum: ")
    idUser_obj = ObjectId(idUser)

    foruns.insert_one({"idUsuario": idUser_obj, "nome_forum": nome_for, "descricao_forum": descricao_for})
    print("[✓] Fórum iserido")

def consultar_forum():
    for f in foruns.find():
        print(f)

def atualizar_forum():
    nome_for = input("Nome do forum que deseja atualizar: ")
    nova_desc = input("Nova descrição: ")

    foruns.update_one({"nome_forum": nome_for}, {"$set":{"descricao_forum":nova_desc}})
    print("[✓] Forum atualizado")     

def deletar_forum():
    nome_for = input("Nome do forum que deseja deletar: ")

    foruns.delete_one({"nome_forum": nome_for})
    print("[✓] Forum deletado")  

# ---- Topico ----
def inserir_topico() :
    idForum = input("Id do forum: ")
    idUser = input("Id do usuario criador: ")
    titulo_topico = input("Titulo do topico: ")
    conteudo_inicial = input("Conteudo do topico: ")
    idForum_obj = ObjectId(idForum)
    idUser_obj = ObjectId(idUser)

    topicos.insert_one({"idForum": idForum_obj, "idUsuario": idUser_obj, "titulo_topico": titulo_topico, "conteudo_inicial": conteudo_inicial, "data_criacao": datetime.today()})
    print("[✓] Topico criado")

def consultar_topico():
    for t in topicos.find():
        print(t)

def atualizar_topico():
    idTopico = input("ID do topico que deseja atualizar: ")
    novo_titulo = input("Novo titulo: ")
    idTopico_obj = ObjectId(idTopico)

    topicos.update_one({"_id": idTopico_obj}, {"$set": {"titulo_topico": novo_titulo}})
    print("[✓] Topico atualizado")     

def deletar_topico():
    idTopico = input("ID do topico que deseja deletar: ")
    idTopico_obj = ObjectId(idTopico) 
    
    topicos.delete_one({"_id": idTopico_obj})
    print("[✓] Topico deletado")  

# ===================== MENU =====================
def menu_mongo():
    while True:
        print("\n=== MENU MONGODB ===")
        print("1 - Inserir usuário")
        print("2 - Consultar usuários")
        print("3 - Atualizar usuário")
        print("4 - Deletar usuário")
        print("5 - Inserir forum")
        print("6 - Consultar forum")
        print("7 - Atualizar forum")
        print("8 - Deletar forum")
        print("9 - Inserir topico")
        print("10 - Consultar topicos")
        print("11 - Atualizar topicos")
        print("12 - Deletar topico")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ")
        try:
            if opcao=="1": inserir_usuario()
            elif opcao=="2": consultar_usuarios()
            elif opcao=="3": atualizar_usuario()
            elif opcao=="4": deletar_usuario()
            elif opcao=="5": inserir_forum()
            elif opcao=="6": consultar_forum()
            elif opcao=="7": atualizar_forum()
            elif opcao=="8": deletar_forum()
            elif opcao=="9": inserir_topico()
            elif opcao=="10": consultar_topico()
            elif opcao=="11": atualizar_topico()
            elif opcao=="12": deletar_topico()
            elif opcao=="0": break
            else: print("[x] Opção inválida!")
        except Exception as e:
            print("[x] Erro na operação:", e)

if __name__=="__main__":
    menu_mongo()
