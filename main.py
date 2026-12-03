from tasks import *

while True:
    CHOICES = ['0', '1', '2', '3', '4', '5']
    print('='*MENU_WIDTH)
    print(f'{"TAREFAS DE BOLSO":^{MENU_WIDTH}}')
    print('='*MENU_WIDTH)
    print('''
    [1] Adicionar tarefa
    [2] Listar tarefas
    [3] Concluir tarefa
    [4] Excluir tarefa
    [5] Estatísticas
    [0] Sair

    ''')
    choice = ''

    while choice not in CHOICES:
        choice = input('Escolha:_ ')

    match choice:
        case '1':
            addTask()
        case '2':
            listTasks()
        case '3':
            finishTask()
        case '4':
            deleteTask()
        case '5':
            stats()
        case '0':
            break