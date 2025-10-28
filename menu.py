from time import sleep


def exibir_menu():
    """Apenas imprime o menu de opções na tela."""
    print('=-=' * 15)
    print('----MENU DE OPÇÕES----'.center(45))
    print('=-=' * 15)
    print('1 = Adicionar nota')
    print('2 = Remover nota')
    print('3 = Mostrar notas')
    print('4 = Verificar status do aluno')
    print('0 = Sair do programa')
    print('=-=' * 15)

def obter_input_numerico(prompt, tipo=int):
    """
    Função 'helper' robusta para pegar números.
    Ela garante que o usuário digite um número válido (int ou float).
    """
    while True:
        try:
            # Tenta converter o input para o tipo desejado (int ou float)
            valor = tipo(input(prompt))
            return valor
        except ValueError:
            print(f"Erro: Por favor, digite um número válido.")

def adicionar_nota(lista_notas):
    """Lógica da Opção 1: Adicionar uma nota."""
    print('*' * 35)
    # Usei a função robusta para garantir que é um float
    nota_aluno = obter_input_numerico('Digite a nota do aluno: ', float)
    lista_notas.append(nota_aluno)
    print(f'Nota {nota_aluno} adicionada com SUCESSO!!')
    print('*' * 35)

def remover_nota(lista_notas):
    """Lógica da Opção 2: Remover uma nota."""
    # Este loop interno é para o sub-menu de remoção
    while True:
        print('*' * 35)
        print("Notas atuais:", lista_notas)
        
        remover = obter_input_numerico('Digite a nota que deseja remover (ou 99 para voltar): ', float)
        
        if remover == 99:
            break # Sai do loop de remoção e volta ao menu principal

        if remover in lista_notas:
            lista_notas.remove(remover)
            print(f'Nota {remover} removida com SUCESSO!!')
        else:
            print('Nota digitada não encontrada na lista.')
        sleep(1.3)

def exibir_notas(lista_notas):
    """Lógica da Opção 3: Mostrar todas as notas."""
    print('*' * 35)
    # Usei 'if not lista_notas' que é uma forma mais "Pythonica"
    # de checar se a lista está vazia.
    if not lista_notas:
        print('Nenhuma nota foi adicionada ainda.')
    else:
        print('Exibindo as notas....')
        for item in lista_notas:
            print(f'- Nota: {item}')
    print('*' * 35)

def verificar_status(lista_notas):
    """Lógica da Opção 4: Calcular média e status."""
    print('*' * 35)
    if not lista_notas:
        print('Nenhuma nota adicionada ainda.')
        print('Selecione a opção 1 para adicionar nota.')
    else:
        media = sum(lista_notas) / len(lista_notas)
        print(f'A média do aluno é: {media:.1f}')
        
        if media >= 7:
            print('Excelente, ALUNO APROVADO!!')
        elif media >= 5:
            print('Estado preocupante, ALUNO EM RECUPERAÇÃO!!')
        else:
            print('Aluno reprovado, NECESSITA DE MAIS ATENÇÃO!! ')
    print('*' * 35)

# --- Função Principal  ---

def main():
    """Função principal que roda o loop do menu."""
    lista_de_notas = []  

    while True:
        exibir_menu()
        
        # Usei uma função robusta para garantir que a opção é um int
        opcao = obter_input_numerico('Digite a opção que deseja: ', int)

        if opcao == 0:
            print("Encerrando o programa. Até logo!")
            break
        elif opcao == 1:
            adicionar_nota(lista_de_notas)
            sleep(1.3)
        elif opcao == 2:
            remover_nota(lista_de_notas)
        elif opcao == 3:
            exibir_notas(lista_de_notas)
            sleep(1.3)
        elif opcao == 4:
            verificar_status(lista_de_notas)
            sleep(1.3)
        else:
            print('ERRO!!!! Digite uma opção válida (0 a 4)!!')
            sleep(1.5)


if __name__ == "__main__":
    main()


# from time import sleep
# nota = []

# while True:
#     print('=-=' * 15)
#     print('----MENU DE OPÇÕES----'.center(45))
#     print('=-=' * 15)
#     print('Opção 1 = Adicionar nota')
#     print('Opção 2 = Remover nota')
#     print('Opção 3 = Mostra notas')
#     print('Opção 4 = Verificar status do aluno')
#     opcao = int(input('Digite a opção que deseja: '))
#     if opcao == 0:
#         break
#     if opcao == 1:
#         print('*' * 35)
#         nota_aluno = float(input('Digite a nota do aluno: '))
#         nota.append(nota_aluno)
#         print(f'Nota {nota_aluno} adicionado com SUCESSO!!')
#         print('*' * 35)
#         sleep(1.3)
#     elif opcao == 2:
#         while True:
#             print('*' * 35)
#             print(nota)
#             remover = float(input('Digite a nota que deseja remover: '))
#             if remover == 99:
#                 break
#             print('*' * 35)
#             if remover in nota:
#                 print(f'Nota {remover} removida com SUCESSO!!')
#                 nota.remove(remover)
#             else:
#                 print('Nota digitada não encontrada na lista, tente novamente!!')
#             sleep(1.3)
#     elif opcao == 3:
#         print('*' * 35)
#         print('Exibindo as notas....')
#         for item in nota:
#             print(item)
#         print('*' * 35)
#         sleep(1.3)
#     elif opcao == 4:
#         if len(nota) == 0:
#             print('Nenhuma nota adicionada ainda.')
#             print('Selecione a opção 1 para adicionar nota.')
#         else:
#             soma = sum(nota)
#             media = soma / len(nota)
#             print('*' * 35)
#             print(f'A média do aluno é: {media:.1f}')
#             if media >= 7:
#                 print('Excelente, ALUNO APROVADO!!')
#             elif media >= 5:
#                 print('Estado preocupante, ALUNO EM RECUPERAÇÃO!!')
#             else:
#                 print('Aluno reprovado, NECESSITA DE MAIS ATENÇÃO!! ')
#             print('*' * 35)
#         sleep(1.3)
#     else:
#         print('ERRO!!!! Digite uma opção válida!!')
#         sleep(1.5)
    