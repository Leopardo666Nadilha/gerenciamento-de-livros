import matplotlib.pyplot as plt

#criando a classe para incluir e armazenar os dados dos livros
class Livro:

    def __init__(self, titulo, autor, genero):
        
        self.titulo = titulo
        self.autor = autor
        self.genero = genero

#função para formatar os dados em informações
    def __str__(self):
    
        return f"A obra {self.titulo} publicado por {self.autor}, do gênero de {self.genero}."

#lista de livros 
biblioteca = []

#lista de nomes para utilizar na busca por títulos
coleção = []

generos = []

#função para cadastrar os livros
def cadastrar_livro(titulo, autor, genero):
    novo_livro = Livro(titulo, autor, genero)
    biblioteca.append(novo_livro)

    print (f"O livro {titulo} foi adicionado à coleção.")

    coleção.append(titulo)

    generos.append(genero)

#função para listar os livros
def lista_livros():
    
    print ("\nColeção de livros na biblioteca: ")

    for livro in biblioteca:

        print(livro)

#livros adicionados à biblioteca
cadastrar_livro("nove noites", "Bernardo Carvalho", "ficção")
cadastrar_livro("relatos de um certo oriente", "Milton Hatoum", "ficção")
cadastrar_livro("edda em prosa", "Snorri Sturluson", "mitologia nórdica")
cadastrar_livro("the walking dead", "Robert Kirkman", "terror")
cadastrar_livro("one punch man", "Yusuke Murata", "mangá")

#listar todos os livros
lista_livros()

#contagem de quantos gêneros cada modalidade tem
contagem = [generos.count(genero) for genero in generos]

#configurações do gráfico
plt.bar(generos, contagem, color = "blue")
plt.tick_params(labelsize = 8)
plt.xlabel('Gêneros')
plt.ylabel('Quantidade')
plt. title('Gráfico de gêneros')

plt.savefig('Gráfico de gêneros')

#função para pesquisar se o livro está na biblioteca
def busca_livros():

    titulo_busca = input("\nInsira o título da obra que procura: ")

    if titulo_busca in coleção:
        print ("A obra faz parte da coleção.")

    else:
        print ("Livro não encontrado.")

#campo de pesquisa de livro
busca_livros()
