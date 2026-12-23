# Guarda a informacao de uma tarefa
class Tarefa:
    def __init__(self, id, descricao, origem, destino, prioridade, estado, robo_atribuido):
        self.id = id
        self.descricao = descricao
        self.origem = origem
        self.destino = destino
        self.prioridade = prioridade
        self.estado = estado
        self.robo_atribuido = robo_atribuido

    def __str__(self):
        robo = self.robo_atribuido or "Nenhum"
        return (f"{self.id} | {self.descricao} | {self.origem} -> {self.destino} | "
                f"Prioridade: {self.prioridade} | Estado: {self.estado} | Robo: {robo}")
