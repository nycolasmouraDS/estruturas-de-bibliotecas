from colorama import Fore, Style

nivel1 = Fore.RED + 'crítico)Muito baixo'
nivel2 = Fore.YELLOW + '(Alerta)Está baixo'
nivel3 = Fore.GREEN + '(Bom)Está médio'
nivel4 = Fore.CYAN + '(Bom)Está alto'
nivel5 = Fore.BLUE + '(Alerta)Muito alto' 


def mensg_alerta(mensagem):
    print(f'{mensagem} o nível do reservatório ')
    print(Style.RESET_ALL)

mensg_alerta(nivel5)

