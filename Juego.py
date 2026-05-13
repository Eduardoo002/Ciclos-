from random import randint

hits = 0
number = None
random_number = randint(0, 20)

while number != random_number or hits < 3:
    number = int(
        input('Ingresa un número:')  # str
    )

    if random_number > number:
        print('El número aleatorio es mayor')
    else:
        print('El número aleatorio es menor')

    hits += 1

else:
    if number == random_number:
        print(f'>>> Felicidades, encontraste el número {random_number}')
    else:
        print(">>> Lo sentimos, no encontraste el número.")