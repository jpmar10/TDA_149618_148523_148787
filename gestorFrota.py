from gestorDados import GestorDados
from tarefa import Tarefa

PRIORIDADES = ["baixa", "media", "alta"]


# Aqui fica tudo o que o programa sabe fazer
class GestorFrota:
    def __init__(self):
        self.lista_robos = []
        self.lista_tarefas = []
        self.lista_localizacoes = []

    # ----- funcoes auxiliares -----
    # Procura pelo id. Se nao encontrar, devolve None
    def procurar_robo(self, id):
        for robo in self.lista_robos:
            if robo.id == id:
                return robo
        return None

    def procurar_tarefa(self, id):
        for tarefa in self.lista_tarefas:
            if tarefa.id == id:
                return tarefa
        return None

    def procurar_local(self, codigo):
        for local in self.lista_localizacoes:
            if local.codigo == codigo:
                return local
        return None

    # Ve se o robo ainda tem trabalho por fazer
    def tem_tarefas_ativas(self, id_robo):
        for tarefa in self.lista_tarefas:
            if tarefa.robo_atribuido == id_robo and tarefa.estado in ["atribuida", "em_execucao"]:
                return True
        return False

    # Pergunta ate escreverem um local que existe
    def pedir_local(self, mensagem):
        codigo = input(mensagem).upper()
        while self.procurar_local(codigo) is None:
            print("Esse local nao existe. Tente outra vez.")
            codigo = input(mensagem).upper()
        return codigo

    # Pergunta ate escreverem uma prioridade certa
    def pedir_prioridade(self):
        prioridade = input("Prioridade (baixa/media/alta): ").lower()
        while prioridade not in PRIORIDADES:
            print("Escreva baixa, media ou alta.")
            prioridade = input("Prioridade (baixa/media/alta): ").lower()
        return prioridade

    # ----- funcionalidades do menu -----
    # Opcao 1
    def carregar_datasets(self):
        dados = GestorDados()
        try:
            self.lista_localizacoes = dados.carregar_localizacoes()
            codigos = [local.codigo for local in self.lista_localizacoes]
            self.lista_robos = dados.carregar_robos(codigos)
            self.lista_tarefas = dados.carregar_tarefas(codigos)
            print("Dados carregados com sucesso.")
        except (OSError, KeyError):
            self.lista_localizacoes = []
            print("Erro ao ler os ficheiros.")

    # Opcao 2: ordenados pelo id
    def listar_robos(self):
        for robo in sorted(self.lista_robos, key=lambda r: r.id):
            print(robo)

    # Opcao 3
    def consultar_robo(self):
        robo = self.procurar_robo(input("ID do robo: ").upper())
        if robo is None:
            print("Nao encontrei esse robo.")
        else:
            print(robo)

    # Opcao 4: ordenados pelo nome
    def listar_localizacoes(self):
        for local in sorted(self.lista_localizacoes, key=lambda l: l.nome):
            print(local)

    # Opcao 5: uma tarefa nova comeca sempre pendente
    def criar_tarefa(self):
        id = input("ID da tarefa: ").upper()
        if id == "" or self.procurar_tarefa(id) is not None:
            print("Escreva um ID que ainda nao exista.")
            return
        descricao = input("Descricao: ")
        if descricao == "":
            print("Falta a descricao.")
            return
        origem = self.pedir_local("Codigo da origem: ")
        destino = self.pedir_local("Codigo do destino: ")
        prioridade = self.pedir_prioridade()
        tarefa = Tarefa(id, descricao, origem, destino, prioridade, "pendente", "")
        self.lista_tarefas.append(tarefa)
        print("Tarefa criada com sucesso.")

    # Opcao 6
    def listar_tarefas(self):
        for tarefa in self.lista_tarefas:
            print(tarefa)

    # Opcao 11: so se ainda nao comecou
    def editar_tarefa(self):
        tarefa = self.procurar_tarefa(input("ID da tarefa: ").upper())
        if tarefa is None:
            print("Nao encontrei essa tarefa.")
        elif tarefa.estado not in ["pendente", "atribuida"]:
            print("Nao pode editar uma tarefa", tarefa.estado)
        else:
            descricao = input("Nova descricao (Enter para nao mudar): ")
            if descricao != "":
                tarefa.descricao = descricao
            tarefa.origem = self.pedir_local("Nova origem: ")
            tarefa.destino = self.pedir_local("Novo destino: ")
            tarefa.prioridade = self.pedir_prioridade()
            print("Tarefa atualizada.")

    # Opcao 12
    def apagar_tarefa(self):
        tarefa = self.procurar_tarefa(input("ID da tarefa: ").upper())
        if tarefa is None:
            print("Nao encontrei essa tarefa.")
        elif tarefa.estado not in ["pendente", "cancelada"]:
            print("So pode apagar tarefas pendentes ou canceladas.")
        else:
            self.lista_tarefas.remove(tarefa)
            print("Tarefa removida.")

    # Opcao 7: o robo tem de estar livre e ter 25% ou mais
    def atribuir_tarefa(self):
        tarefa = self.procurar_tarefa(input("ID da tarefa: ").upper())
        robo = self.procurar_robo(input("ID do robo: ").upper())
        if tarefa is None or robo is None:
            print("Nao encontrei a tarefa ou o robo.")
        elif tarefa.estado != "pendente":
            print("A tarefa nao esta pendente.")
        elif not robo.esta_disponivel():
            print("Esse robo nao esta livre.")
        elif robo.bateria < 25:
            print("O robo tem pouca bateria (precisa de 25%).")
        else:
            tarefa.estado = "atribuida"
            tarefa.robo_atribuido = robo.id
            robo.estado = "ocupado"
            print("Tarefa atribuida.")

    # Opcao 8
    def executar_tarefa(self):
        tarefa = self.procurar_tarefa(input("ID da tarefa: ").upper())
        if tarefa is None or tarefa.estado not in ["atribuida", "em_execucao"]:
            print("A tarefa nao existe ou nao esta atribuida.")
            return
        robo = self.procurar_robo(tarefa.robo_atribuido)
        if robo is None or robo.estado in ["carregamento", "indisponivel"]:
            print("O robo nao pode executar a tarefa.")
            return
        # percurso: posicao do robo -> origem -> destino
        atual = self.procurar_local(robo.localizacao).distancia_base
        origem = self.procurar_local(tarefa.origem).distancia_base
        destino = self.procurar_local(tarefa.destino).distancia_base
        # gasta 0.2% de bateria por cada unidade de distancia
        distancia = abs(atual - origem) + abs(origem - destino)
        robo.bateria = max(0, robo.bateria - distancia * 0.2)
        robo.alterar_localizacao(tarefa.destino)
        tarefa.estado = "concluida"
        # so fica livre se nao tiver mais tarefas
        if self.tem_tarefas_ativas(robo.id):
            robo.estado = "ocupado"
        else:
            robo.estado = "disponivel"
        print("Tarefa concluida.")
        print(robo)

    # Opcao 9
    def carregar_robo(self):
        robo = self.procurar_robo(input("ID do robo: ").upper())
        if robo is None:
            print("Nao encontrei esse robo.")
        elif robo.estado in ["ocupado", "indisponivel"]:
            print("Nao pode carregar um robo", robo.estado)
        else:
            robo.estado = "carregamento"
            print("A carregar...")
            robo.carregar_bateria()
            robo.estado = "disponivel"
            print("Bateria a 100%.")

    # Opcao 10: contar robos e tarefas
    def consultar_estado_frota(self):
        total = len(self.lista_robos)
        print("Total de robos:", total)
        for estado in ["disponivel", "ocupado", "carregamento", "indisponivel"]:
            quantos = 0
            for robo in self.lista_robos:
                if robo.estado == estado:
                    quantos += 1
            print(f"{estado}: {quantos}")
        if total > 0:
            media = sum(robo.bateria for robo in self.lista_robos) / total
            print(f"Bateria media: {media:.1f}%")
        for estado in ["pendente", "atribuida", "em_execucao", "concluida", "cancelada"]:
            quantas = 0
            for tarefa in self.lista_tarefas:
                if tarefa.estado == estado:
                    quantas += 1
            print(f"Tarefas com estado {estado}: {quantas}")
