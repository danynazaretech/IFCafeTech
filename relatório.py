from abc import ABC, abstractmethod

class Relatorio(ABC):
    # Representa uma classe abstrata que define "o que" uma classe deve fazer, mas não necessariamente "como" ela deve fazer.

    @abstractmethod
    def gerar(self): 
        ... # Esses 3 pontos  implica que quando for herda a classe abstrata vocÊ terá de obrigatóriamente
            # implementá-la.

class RelatorioEstatisticas(Relatorio):
    def __init__(self, sistema):
        self.sistema = sistema

    def gerar(self):
        for propriedade in self.sistema.propriedades:
            print(propriedade.nome, propriedade.produtividade())


'''
EXERCÍCIO — GERENCIAMENTO POLIMÓRFICO DE RELATÓRIOS
============================================================

Crie uma forma de gerenciar diferentes tipos de relatórios
dentro do próprio sistema CaféTech.

O sistema deverá trabalhar com diferentes classes de
relatórios, todas herdando da classe abstrata Relatorio.

Exemplo:

    relatorios = [

        RelatorioEstatisticas(sistema),
        RelatorioPropriedades(sistema),
        RelatorioProducao(sistema),
        RelatorioFaturamento(sistema),
        RelatorioCafe(sistema)

    ]

Percorra a lista utilizando um único laço:

    for relatorio in relatorios:
        relatorio.gerar()

'''