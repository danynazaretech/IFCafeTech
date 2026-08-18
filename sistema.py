from cafe import Cafe
from producao import Producao
from propriedade import Propriedade

class Sistema:
    '''
    O sistema oepresenta o programa inteiro 
    organizando os dados da lista de 'Cafe' e qual a sua 
    relação a propriedade onde está plantado o café.

    Praticamente essa classe é onde descreve o modelo de
    negócio do do sistema.
    '''

    def __init__(self):
        self.cafes = []
        self.propriedades = []


    def cadastrar_cafe(self, cafe):
        # responsável por cadastrar o cafe a lista
        self.cafes.append(cafe)

    def cadastrar_propriedade(self, propriedade):
        # ou cadastrar a propriedade 
        self.propriedades.append(propriedade)

    

    def listar_cafes(self):
        # Faz a Análise de qual a relação da quantidade 
        # de café no  sistema
        if not self.cafes:
            print("Nenhum café cadastrado.")
            return

        for i, cafe in enumerate(self.cafes):
            print(i, "-", cafe)

    def listar_propriedades(self):
        # A mesma análise é equivalente para entender de qual a relação da quantidade 
        # de café no  sistema, uma vez que as propriedades cultivam cafe.
        if not self.propriedades:
            print("Nenhuma propriedade cadastrada.")
            return

        for i, propriedade in enumerate(self.propriedades):

            print(
                i,
                "-",
                propriedade.nome,
                "-",
                propriedade.area_hectares,
                "hectares"
            )

    def mostrar_estatisticas(self):
        # Responsável por apresentar analise estatística da produtividade 
        # O método é responsável aprenas por apresentar os dados e não calcular
        if not self.propriedades:
            print("Nenhuma propriedade cadastrada.")
            return

        print("\n===== ESTATÍSTICAS =====")

        for propriedade in self.propriedades:

            print("\nPropriedade:", propriedade.nome)

            print(
                "Produção:",
                propriedade.total_sacas(),
                "sacas"
            )

            print(
                "Produtividade:",
                propriedade.produtividade(),
                "sacas/hectare"
            )
