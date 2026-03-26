from gerarMapa import gerarMapa
from exibirMapa import exibirMapa
from time import sleep
from random import randint

bola = [0,0]
mapa = gerarMapa()
seeker = [randint(0,9),randint(0,9)]

print("Esse é Micael: 👤\n")
sleep(1.5)
print("Essa é sua bola: 🏀")
sleep(1.5)
print("👤 Micael quer pegar sua 🏀 bola!!!!")
sleep(1.5)
print("Esconda a bola:\n")
sleep(0.6)
exibirMapa(mapa,bola,seeker)

print("\nO LOCAL A SER DIGITADO PARA ESCONDER A BOLA DEVE SER DE 0 A 9. EX: 8,4")
sleep(0.6)
cord = input("Cordenada que voce vai esconder a bola: ")
bola = [int(cord[0]),int(cord[2])]




for i in range(100):
    seeker = [randint(0,9),randint(0,9)]
    print("\n")
    print("\n==================================================")
    exibirMapa(mapa,bola,seeker)


    if seeker == bola:
        print("\nELE ACHOU SUA BOLA, FIM DE JOGO")
        break
    sleep(0.4)

if seeker != bola:
    print("\nMICAEL NÃO ACHOU SUA BOLA, PARABENS!")

        





       
        


