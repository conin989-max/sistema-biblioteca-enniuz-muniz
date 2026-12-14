
from conexao import conectar


# 1. LISTAR TODOS OS LIVROS
def listar_livros():
    conn = conectar()
    cursor = conn.cursor()

    try:
        sql = """
        SELECT codigo_geral, isbn, titulo, genero,
               editora, ano_publicacao
        FROM livro
        ORDER BY codigo_geral DESC
        """

        cursor.execute(sql)
        return cursor.fetchall()

    finally:
        cursor.close()
        conn.close()

def buscar_livros_genero(genero):
    conn = conectar()
    cursor = conn.cursor()

    try:
        sql = """
        SELECT codigo_geral, isbn, titulo, genero,
               editora, ano_publicacao
        FROM livro
        WHERE genero LIKE %s
        ORDER BY titulo ASC
        """

        cursor.execute(sql, (f"%{genero}%",))
        return cursor.fetchall()

    finally:
        cursor.close()
        conn.close()


# 2. BUSCAR LIVROS PELO TITULO
def buscar_livros(termo):
    conn = conectar()
    cursor = conn.cursor()

    try:
        sql = """
        SELECT codigo_geral, isbn, titulo, genero,
               editora, ano_publicacao
        FROM livro
        WHERE titulo LIKE %s
        ORDER BY titulo ASC
        """

        cursor.execute(sql, (f"%{termo}%",))
        return cursor.fetchall()

    finally:
        cursor.close()
        conn.close()


# 3. INSERIR UM NOVO LIVRO
def inserir_livro(isbn, titulo, genero, editora, ano):
    conn = conectar()
    cursor = conn.cursor()

    try:
        sql = """
        INSERT INTO livro
        (isbn, titulo, genero, editora, ano_publicacao)
        VALUES (%s, %s, %s, %s, %s)
        """

        cursor.execute(
            sql,
            (isbn, titulo, genero, editora, int(ano))
        )

        conn.commit()

    finally:
        cursor.close()
        conn.close()


# 4. EXCLUIR UM LIVRO
def excluir_livro(codigo_geral):
    conn = conectar()
    cursor = conn.cursor()

    try:
        sql = "DELETE FROM livro WHERE codigo_geral = %s"

        cursor.execute(sql, (int(codigo_geral),))

        conn.commit()

    finally:
        cursor.close()
        conn.close()
