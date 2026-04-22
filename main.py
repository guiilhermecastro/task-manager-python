from database import conectar, criar_tabela

def adicionar_tarefa(titulo):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO tarefas (titulo) VALUES (?)", (titulo,))
    conn.commit()
    conn.close()
    print("✅ Tarefa adicionada!")

def listar_tarefas():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tarefas")
    tarefas = cursor.fetchall()
    conn.close()
    if not tarefas:
        print("Nenhuma tarefa encontrada.")
    else:
        print("\n📋 Suas tarefas:")
        for t in tarefas:
            print(f"  [{t[0]}] {t[1]} — {t[2]}")

def concluir_tarefa(id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("UPDATE tarefas SET status = 'concluída' WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    print("✅ Tarefa marcada como concluída!")

def deletar_tarefa(id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tarefas WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    print("🗑️ Tarefa removida!")

def menu():
    criar_tabela()
    while True:
        print("\n===== GERENCIADOR DE TAREFAS =====")
        print("1. Adicionar tarefa")
        print("2. Listar tarefas")
        print("3. Concluir tarefa")
        print("4. Deletar tarefa")
        print("5. Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            titulo = input("Nome da tarefa: ")
            if titulo.strip():
                adicionar_tarefa(titulo)
            else:
                print("⚠️ O nome não pode ser vazio.")
        elif opcao == "2":
            listar_tarefas()
        elif opcao == "3":
            listar_tarefas()
            id = int(input("ID da tarefa para concluir: "))
            concluir_tarefa(id)
        elif opcao == "4":
            listar_tarefas()
            id = int(input("ID da tarefa para deletar: "))
            deletar_tarefa(id)
        elif opcao == "5":
            print("Até logo!")
            break
        else:
            print("⚠️ Opção inválida.")

menu()