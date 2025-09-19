from colorama import Fore, Style, init
init(autoreset=True)
PrizeList = [Fore.GREEN + "$10", Fore.GREEN + "$25", Fore.GREEN + "$50" , Fore.GREEN + "$100" , Fore.GREEN + "$500" , Fore.GREEN + "$1,000" , Fore.GREEN + "$5,000" , Fore.GREEN + "$10,000" , Fore.GREEN + "$20,000" , Fore.GREEN + "$50,000"  , Fore.GREEN + "$75,000" , Fore.GREEN + "$100,000" , Fore.GREEN + "$500,000" , Fore.GREEN + "$1,000,000" , Fore.GREEN + "$7,000,000"]

def ScoreWrong(Q_No : int):
    Checkpoints = [1, 4, 8 ,12]
    if Q_No > 12 :
        Index = 3
    elif Q_No > 8 and Q_No<12 :
        Index = 2
    elif Q_No >4  and Q_No <8:
        Index = 1
    else:
        Index = 0

    Prize = PrizeList[Checkpoints[Index] - 1]
    print(f"YOU HAVE WON {Prize}!!")

def ScoreQuit(Q_No : int):
    print(f"YOU HAVE WON {PrizeList[Q_No - 1]}!!")
