import psycopg2

class Conexao:
    @staticmethod
    def obter_conexao():
        try:
            conexao = psycopg2.connect(
                host="localhost",
                database="mercadinho",
                user="postgres",
                password="22122000"
            )
            return conexao
        except Exception as e:
            print(f"Erro ao conectar ao banco de dados: {e}")
            return None