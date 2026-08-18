from cafe import Cafe

class Producao:
    '''
    Os dados principais que Define a Produção do Cafe
        cafe-> Objeto Café 
        saca -> Inteiro
        data -> Str/Date 
        '''

    def __init__(self, cafe, sacas, data):
        self.cafe = cafe # composição: O objeto produção guarda referÊncia dodo objeto café
        self.sacas = sacas 
        self.data = data
    
from cafe import Cafe


class Producao:
    '''
    Representa uma produção de café.

    Os dados principais que definem uma Produção:

        cafe  -> objeto da classe Cafe
        sacas -> quantidade de sacas produzidas
        data  -> data da produção
    '''

    def __init__(self, cafe, sacas, data):

        # Composição:
        # Producao possui uma referência para um objeto Cafe.
        self.cafe = cafe

        self.sacas = sacas
        self.data = data


# ============================================================
# EXERCÍCIOS
# ============================================================

'''
1. REPRESENTAÇÃO DO OBJETO
------------------------------------------------------------

Crie o método __str__() para representar uma produção.

2. VALOR DA PRODUÇÃO
------------------------------------------------------------

Crie o método:

    calcular_valor()

O método deve calcular o valor total da produção.

Fórmula:

    valor = quantidade de sacas × preço da saca

Lembre-se que o preço está dentro do objeto Cafe.

3. ALTERAR A PRODUÇÃO
------------------------------------------------------------

Crie o método:

    alterar_sacas(nova_quantidade)

O método deverá alterar a quantidade de sacas produzidas.

4. VALIDAR A PRODUÇÃO
------------------------------------------------------------

Não permita que uma produção seja criada com:

    0 sacas
    quantidade negativa


5. COMPARAR PRODUÇÕES
------------------------------------------------------------

Crie o método:

    maior_que(outra_producao)

O método deverá comparar a quantidade de sacas
produzidas.

6. CONVERSÃO PARA DÓLAR
------------------------------------------------------------

Crie o método:

    valor_em_dolar(cotacao)

O método deverá calcular o valor da produção em dólares.

Fórmula:

    valor em dólar =
        valor da produção em reais / cotação do dólar


7. PRODUÇÃO POR HECTARE
------------------------------------------------------------

Crie o método:

    produtividade(area_hectares)

Calcule:

    produtividade =
        sacas produzidas / área em hectares

8. RESUMO DA PRODUÇÃO
------------------------------------------------------------

Crie o método:

    resumo()

O método deverá apresentar:
    RESUMO DA PRODUÇÃO



9. ANÁLISE DE PRODUÇÃO
------------------------------------------------------------

Crie o método:

    classificar()

O método deverá classificar a produção de cafe .

10. DESAFIO
------------------------------------------------------------

Crie um método:

    comparar_valor(outra_producao)

O método deverá comparar o valor financeiro
de duas produções.

Exemplo:

    Produção A:
        500 sacas × R$ 1.200
        = R$ 600.000

    Produção B:
        400 sacas × R$ 1.500
        = R$ 600.000

O método deverá informar qual produção possui
maior valor financeiro.

Se forem iguais, deverá informar:

    "As produções possuem o mesmo valor."
'''