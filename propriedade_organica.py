from propriedade import Propriedade

class PropriedadeOrganica(Propriedade):
    # Descreve os dados que define conde o café está  sendo plantado de forma orgânica
    # Herda as características de uma propriedade comum
    def __init__(self, nome, proprietario, area_hectares, certificacao):
        super().__init__(nome, proprietario, area_hectares)
        self.certificacao = certificacao

    def produtividade(self):
        # reaproveita o cálculo da classe mãe e adiciona um bônus
        return super().produtividade() * 1.05

'''
============================================================
EXERCÍCIO — POLIMORFISMO NO CAFÉTECH
============================================================

Explore o conceito de POLIMORFISMO criando diferentes
tipos de propriedades produtoras de café em 5 regiões
da América Latina.

Cada região deverá possuir características específicas
de produção.

Crie uma classe base:

    Propriedade

Depois crie pelo menos 5 classes especializadas:

    PropriedadeBrasil
    PropriedadeColombia
    PropriedadeCostaRica
    PropriedadeGuatemala
    PropriedadeMexico


Todas as classes deverão possuir um método:

    calcular_produtividade()

Porém, cada classe deverá implementar o método
de uma maneira diferente, considerando características
específicas da região.

Exemplo:

    propriedade.calcular_produtividade()

deverá produzir resultados diferentes dependendo
do tipo de propriedade.

------------------------------------------------------------
OBJETIVO
------------------------------------------------------------

Demonstrar que diferentes objetos podem responder
à mesma mensagem de maneiras diferentes.

Ou seja:

    objeto.calcular_produtividade()

é o mesmo método, mas seu comportamento pode mudar
dependendo do objeto.

------------------------------------------------------------
DESAFIO
------------------------------------------------------------

Crie uma lista contendo diferentes tipos de propriedades:

    propriedades = [
        PropriedadeBrasil(...),
        PropriedadeColombia(...),
        PropriedadeCostaRica(...),
        PropriedadeGuatemala(...),
        PropriedadeMexico(...)
    ]

Percorra a lista utilizando um único código:

    for propriedade in propriedades:
        print(
            propriedade.calcular_produtividade()
        )

Não utilize:

    if propriedade.tipo == "Brasil":
        ...

    elif propriedade.tipo == "Colombia":
        ...

A ideia é utilizar POLIMORFISMO.

------------------------------------------------------------
PERGUNTAS PARA RESPONDER
------------------------------------------------------------

1. Qual é a classe base?

2. Quais são as classes especializadas?

3. Qual método está sendo sobrescrito?

4. Por que o mesmo método apresenta comportamentos
   diferentes?

5. Onde ocorre o polimorfismo?

6. Qual é a vantagem de utilizar polimorfismo em vez
   de vários if/elif?

7. O que aconteceria se adicionássemos uma nova região?



============================================================
'''