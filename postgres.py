import psycopg2
from datetime import datetime, date

PG_CONFIG = {
    "dbname": "db_atv_2.1",
    "user": "professor",
    "password": "professor",
    "host": "database-atv-2.cokf1jamezbg.us-east-1.rds.amazonaws.com",
    "port": "5432"
}

def conectar_pg():
    try:
        conn = psycopg2.connect(**PG_CONFIG)
        return conn
    except Exception as e:
        print("[x] Erro ao conectar ao PostgreSQL:", e)
        return None

# ---- Usuário ----
def inserir_usuario():
    conn = conectar_pg()
    if not conn: return
    cursor = conn.cursor()
    try:
        nome = input("Nome: ")
        email = input("Email: ")
        senha = input("Senha: ")
        data_nasc = input("Data de nascimento (YYYY-MM-DD): ")
        data_cadastro = date.today()
        ultimo_login = datetime.now()
        cursor.execute("""
            INSERT INTO "Usuarios" (nome, email, senha, data_nascimento, data_cadastro, ultimo_login)
            VALUES (%s,%s,%s,%s,%s,%s);
        """, (nome,email,senha,data_nasc,data_cadastro,ultimo_login))
        conn.commit()
        print("[✓] Usuário cadastrado")
    except Exception as e:
        conn.rollback()
        print("[x] Erro:", e)
    finally:
        cursor.close()
        conn.close()

def consultar_usuarios():
    conn = conectar_pg()
    if not conn: return
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM "Usuarios";')
    for linha in cursor.fetchall():
        print(f"ID: {linha[0]}, Nome: {linha[1]}, Email: {linha[2]}, Data Nasc: {linha[4]}")
    cursor.close()
    conn.close()

def atualizar_usuario():
    conn = conectar_pg()
    if not conn: return
    cursor = conn.cursor()
    id_user = input("ID do usuário que deseja atualizar: ")
    novo_nome = input("Novo nome: ")
    cursor.execute('UPDATE "Usuarios" SET nome=%s WHERE "Usuarios"."idUsuario"=%s;', (novo_nome, id_user))
    conn.commit()
    print("[✓] Usuário atualizado")
    cursor.close()
    conn.close()

def deletar_usuario():
    conn = conectar_pg()
    if not conn: return
    cursor = conn.cursor()
    id_user = input("ID do usuário que deseja deletar: ")
    cursor.execute('DELETE FROM "Usuarios" WHERE "Usuarios"."idUsuario"=%s;', (id_user,))
    conn.commit()
    print("[✓] Usuário deletado")
    cursor.close()
    conn.close()

# ---- Forum ----
def inserir_forum():
    conn = conectar_pg()
    if not conn: return
    cursor = conn.cursor()
    idUser = input("Id do usuario: ")
    nome_forum = input("Nome do forum: ")
    descricao_forum = input("Descrição do forum: ")
    cursor.execute('INSERT INTO "foruns" ("idUsuario", nome_forum, descricao_forum) VALUES (%s,%s, %s);', (idUser, nome_forum, descricao_forum))
    conn.commit()
    print("[✓] Forum cadastrado")
    cursor.close()
    conn.close()

def consultar_foruns():
    conn = conectar_pg()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM "foruns";')
    for linha in cursor.fetchall():
        print(f"ID: {linha[0]}, Nome: {linha[2]}, Descrição: {linha[3]}")
    cursor.close()
    conn.close()

def atualizar_foruns():
    conn = conectar_pg()
    cursor = conn.cursor()
    id_for = input("ID do forum que deseja atualizar: ")
    nova_desc = input("Nova descrição: ")
    cursor.execute('UPDATE "foruns" SET descricao_forum=%s WHERE idforuns=%s;', (nova_desc, id_for))
    conn.commit()
    print("[✓] Forum atualizado")
    cursor.close()
    conn.close()

def deletar_forum():
    conn = conectar_pg()
    cursor = conn.cursor()
    id_for = input("ID do forum que deseja deletar: ")
    cursor.execute('DELETE FROM "foruns" WHERE idforuns=%s;', (id_for,))
    conn.commit()
    print("[✓] Forum deletado")
    cursor.close()
    conn.close()

# ---- Topico ----
def inserir_topico():
    conn = conectar_pg()
    cursor = conn.cursor()
    forum_id = input("ID do forum: ")
    titulo = input("Titulo do topico: ")
    conteudo = input("Conteudo inicial: ")
    data_criacao = datetime.now()
    data_finalizacao = datetime.now()
    cursor.execute('''
        INSERT INTO "Topico" ("idforum", "titulo_topico", "conteudo_inicial", "data_criacao", "data_finalizacao")
        VALUES (%s, %s, %s, %s, %s);
    ''', (forum_id, titulo, conteudo, data_criacao, data_finalizacao))
    conn.commit()
    print("[✓] Tópico inserido")
    cursor.close()
    conn.close()

def consultar_topicos():
    conn = conectar_pg()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM "Topico";')
    for t in cursor.fetchall():
        print(t)

def atualizar_topico():
    conn = conectar_pg()
    cursor = conn.cursor()
    id_topico = int(input("ID do tópico que deseja atualizar: "))
    novo_titulo = input("Novo título: ")
    novo_conteudo = input("Novo conteúdo: ")
    cursor.execute('''
        UPDATE "Topico"
        SET "titulo_topico" = %s, "conteudo_inicial" = %s
        WHERE "idTopico" = %s;
    ''', (novo_titulo, novo_conteudo, id_topico))
    conn.commit()
    print("[✓] Tópico atualizado")
    cursor.close()
    conn.close()


def deletar_topico():
    conn = conectar_pg()
    cursor = conn.cursor()
    id_topico = int(input("ID do tópico que deseja deletar: "))
    cursor.execute('DELETE FROM "Topico" WHERE "idTopico" = %s;', (id_topico,))
    conn.commit()
    print("[✓] Tópico deletado")
    cursor.close()
    conn.close()

# ===================== MENU =====================
def menu_postgres():
    while True:
        print("\n=== MENU POSTGRESQL ===")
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
        print("11 - Atualizar topico")
        print("12 - Deletar topico")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ")
        try:
            if opcao=="1": inserir_usuario()
            elif opcao=="2": consultar_usuarios()
            elif opcao=="3": atualizar_usuario()
            elif opcao=="4": deletar_usuario()
            elif opcao=="5": inserir_forum()
            elif opcao=="6": consultar_foruns()
            elif opcao=="7": atualizar_foruns()
            elif opcao=="8": deletar_forum()
            elif opcao=="9": inserir_topico()
            elif opcao=="10": consultar_topicos()
            elif opcao=="11": atualizar_topico()
            elif opcao =="12": deletar_topico()
            elif opcao=="0": break
            else: print("[x] Opção inválida!")
        except Exception as e:
            print("[x] Erro na operação:", e)

if __name__=="__main__":
    menu_postgres()
