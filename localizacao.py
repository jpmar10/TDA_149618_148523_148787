# Guarda a informacao de um local
class Localizacao:
    def __init__(self, codigo, nome, distancia_base):
        self.codigo = codigo
        self.nome = nome
        self.distancia_base = distancia_base

    def __str__(self):
        return f"{self.codigo} | {self.nome} | Distancia a base: {self.distancia_base:g}"
