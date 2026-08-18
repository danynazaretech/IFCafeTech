class Cafe:
    '''
     A classe ainda não é um café de verdade, 
     é a receita de da estrutura de um objeto Cafe.

    Ela define as informações terá e comportamentos 
    ele poderá realizar.
    '''
    def __init__(self, nome, variedade, safra, preco_saca):
        '''
        O construtor é um elemento chamado toda vez que 
        um objeto Café é criado.
        
        Os dados principais que Define o Cafe:
        nome -> Srt
        variedade ->Str, 
        safra -> Data/Str, 
        preco_saca -> Float
        '''

        # Atributos que define o Café

        #  self.nome => attributo da classe
        #  nome => dado passado para o objeto
        self.nome = nome
        self.variedade = variedade
        self.safra = safra
        self.preco_saca = preco_saca


    ''' Exercício
    ---------------------------------------
        Introduza o método de cotação em dólar no café.
    ---------------------------------------
    '''

    def __str__(self):
        """
        Define como o objeto Cafe será apresentado
        quando utilizarmos print().
        """
        return f"{self.nome} - {self.variedade} - Safra {self.safra}"


cafe1 = Cafe(
    "Boa Vista",
    "Arábica",
    2026,
    1200.0
)

print(cafe1.__str__())

cafe2 = Cafe(
    "Montanha",
    "Especial",
    2026,
    1500.0
)

print(cafe2.__str__())

''' 
 ------------------------------------------------------------
EXERCÍCIO — RESPONSABILIDADES DA CLASSE Cafe
------------------------------------------------------------

Faça uma análise e implemente quais comportamentos
definem o objeto Cafe e, portanto, devem ficar dentro
da classe Cafe.

Depois, identifique quais comportamentos não pertencem
à classe Cafe e explique onde eles deveriam ficar.

Considere os seguintes métodos:

    ├── Métodos
    │
    ├── __str__()
    │
    ├── preco_em_dolar()
    │
    ├── reajustar_preco()
    │
    ├── classificar_cafe()
    │
    ├── calcular_venda()
    │
    └── gerar_relatorio_producao()

------------------------------------------------------------
'''