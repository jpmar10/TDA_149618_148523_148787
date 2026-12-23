# Guarda a informacao de um robo
class Robo:
    def __init__(self, id, modelo, bateria, localizacao, estado):
        self.id = id
        self.modelo = modelo
        self.bateria = bateria
        self.localizacao = localizacao
        self.estado = estado

    # Enche a bateria
    def carregar_bateria(self):
        self.bateria = 100

    # Muda o robo de sitio
    def alterar_localizacao(self, codigo):
        self.localizacao = codigo

    # Diz se o robo esta livre
    def esta_disponivel(self):
        return self.estado == "disponivel"

    # O texto que aparece quando fazemos print
    def __str__(self):
        return (f"{self.id} | {self.modelo} | Bateria: {self.bateria:g}% | "
                f"Localizacao: {self.localizacao} | Estado: {self.estado}")
