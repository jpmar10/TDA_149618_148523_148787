from gestorFrota import GestorFrota


# O programa comeca aqui
class Main:
    def mostrar_menu(self):
        print("\n================ ROBOFLEET ================")
        print("1. Carregar datasets")
        print("2. Listar robos")
        print("3. Consultar robo")
        print("4. Listar localizacoes")
        print("5. Criar tarefa")
        print("6. Listar tarefas")
        print("7. Atribuir tarefa a um robo")
        print("8. Executar tarefa")
        print("9. Carregar bateria de um robo")
        print("10. Consultar estado da frota")
        print("11. Editar tarefa")
        print("12. Apagar tarefa")
        print("0. Sair")
        print("===========================================")

    def executar(self):
        gestor = GestorFrota()
        opcao = ""

        # Repete o menu ate escolherem 0
        while opcao != "0":
            self.mostrar_menu()
            opcao = input("Escolha uma opcao: ")
            if opcao == "1":
                gestor.carregar_datasets()
            elif opcao != "0" and not gestor.lista_localizacoes:
                print("\nCarregue primeiro os datasets (opcao 1).")

            elif opcao == "2":
                gestor.listar_robos()
            elif opcao == "3":
                gestor.consultar_robo()
            elif opcao == "4":
                gestor.listar_localizacoes()
            elif opcao == "5":
                gestor.criar_tarefa()
            elif opcao == "6":
                gestor.listar_tarefas()
            elif opcao == "7":
                gestor.atribuir_tarefa()
            elif opcao == "8":
                gestor.executar_tarefa()
            elif opcao == "9":
                gestor.carregar_robo()
            elif opcao == "10":
                gestor.consultar_estado_frota()
            elif opcao == "11":
                gestor.editar_tarefa()
            elif opcao == "12":
                gestor.apagar_tarefa()
            elif opcao == "0":
                print("\nA sair do programa. Adeus!")
            else:
                print("\nOpcao errada! Escolha um numero de 0 a 12.")


Main().executar()
