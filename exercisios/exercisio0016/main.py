
import peewee

# Conexão com o banco SQLite
db = peewee.SqliteDatabase('cad.db')


# Modelo Pessoa
class Pessoa(peewee.Model):
    nome = peewee.CharField(max_length=100, unique=True, null=False)
    bairro = peewee.CharField(max_length=100, null=False)

    class Meta:
        database = db
        table_name = 'tab_pessoa'


# Conectar ao banco
db.connect()

# Criar tabela caso não exista
db.create_tables([Pessoa])

# Listagem de pessoas
galera = Pessoa.select()

for p in galera:
    print(f"{p.nome} mora em {p.bairro}")

# Fechar conexão
db.close()
