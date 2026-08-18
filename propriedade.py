from cafe import Cafe
from producao import Producao


class Propriedade:

    def __init__(self, nome, proprietario, area_hectares):
        self.nome = nome
        self.proprietario = proprietario
        self._area_hectares = area_hectares
        self.producoes = [] # A propriedade nasce sem nenhuma produção registrafa
        # A lista cresce conforme as produções forem aumentando
    

    # Encapsulamento de dados
    @property # Significa que quando alguem tenta ler  execute  propriedade.area_hectares. Nesse caso não coloque parênteses.
    def area_hectares(self):
        #
        return self._area_hectares

    @area_hectares.setter
    def area_hectares(self, valor):
        if valor < 0:
            raise ValueError("Área não pode ser negativa")
        self._area_hectares = valor
    # Encapsulamento de dados

    def registrar_producao(self, producao):
        # Ele não cria a produção, apenas guarda a lista
        self.producoes.append(producao)

    def total_sacas(self):
        #Responsável por calcular quanto produziu no total
        total = 0

        for producao in self.producoes:
            total += producao.sacas # utiliza os dados da produção para calcular o número de sacas

        return total

    def produtividade(self):
        #Executa os cálculos das sacas por hectares
        if self.area_hectares == 0:
            # vetifica se há dado de hectares inconsistente
            return 0

        return self.total_sacas() / self.area_hectares