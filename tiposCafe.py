
from cafe import Cafe

'''
Esse Arquivo as classes específicas que representam
café possuem formas diferentes de calcular o seu preço.
O polimorfismo implica que os filhos de uma classe
podem possuir comportamentos diferenciados, porém com
o mesmo protocolo de funcionamento que a  classe pai
'''

class CafeTradicional(Cafe):

    def calcular_preco(self):
        return self.preco_saca

class CafeEspecial(Cafe):

    def calcular_preco(self):
        return self.preco_saca * 1.20

class CafeExportacao(Cafe):

    def calcular_preco(self):
        return self.preco_saca * 1.30

'''
Exercícios

Crie uma nova classe Venda responsável por representar a comercialização dos diferentes tipos de café do CaféTech.

A classe deverá receber um objeto Cafe, a quantidade de sacas vendidas e a data da venda.

Utilize o polimorfismo para que a classe Venda consiga calcular o valor da venda sem precisar verificar se o café é CafeTradicional, CafeEspecial ou CafeExportacao.
'''