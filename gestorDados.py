import csv
import os

from localizacao import Localizacao
from robo import Robo
from tarefa import Tarefa

# pasta data, ao lado da pasta src
PASTA = os.path.join(os.path.dirname(__file__), "..", "data")


# Le os ficheiros CSV
class GestorDados:
    def ler_ficheiro(self, nome):
        # utf-8-sig remove a marca invisivel no inicio do ficheiro
        with open(os.path.join(PASTA, nome), encoding="utf-8-sig", newline="") as ficheiro:
            return list(csv.DictReader(ficheiro))

    # Cria os locais
    def carregar_localizacoes(self):
        lista = []
        for linha in self.ler_ficheiro("locations.csv"):
            try:
                distancia = float(linha["distancia_base"])
                lista.append(Localizacao(linha["codigo"], linha["nome"], distancia))
            except ValueError:
                print("Localizacao invalida ignorada:", linha["codigo"])
        return lista

    # Cria os robos (ignora os que tiverem dados errados)
    def carregar_robos(self, codigos):
        lista = []
        ids = []
        for linha in self.ler_ficheiro("robots.csv"):
            try:
                bateria = float(linha["bateria"])
            except ValueError:
                bateria = -1
            if (linha["id"] in ids or bateria < 0 or bateria > 100
                    or linha["localizacao"] not in codigos):
                print("Robo invalido ignorado:", linha["id"])
            else:
                ids.append(linha["id"])
                lista.append(Robo(linha["id"], linha["modelo"], bateria,
                                  linha["localizacao"], linha["estado"]))
        return lista

    # Cria as tarefas (ignora as que tiverem dados errados)
    def carregar_tarefas(self, codigos):
        lista = []
        ids = []
        for linha in self.ler_ficheiro("tasks.csv"):
            if (linha["id"] in ids or linha["origem"] not in codigos
                    or linha["destino"] not in codigos):
                print("Tarefa invalida ignorada:", linha["id"])
            else:
                ids.append(linha["id"])
                lista.append(Tarefa(linha["id"], linha["descricao"], linha["origem"],
                                    linha["destino"], linha["prioridade"],
                                    linha["estado"], linha["robo_atribuido"]))
        return lista
