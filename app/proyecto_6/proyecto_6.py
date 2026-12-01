import random

print("=================================================\n      ADIVINA EL NÚMERO SECRETO (0 - 100)\n=================================================\n")

nombre_jugador = input("Ingresa tu nombre de jugador: ")

numero_secreto = random.randint(0, 100)

intentos_maximos = 8

intentos_realizados = 0

adivinado = False

historial_intentos = []

print(f"\n¡Hola {nombre_jugador}! He pensado un número entre 0 y 100.")

print(f"Tienes exactamente {intentos_maximos} intentos para descubrirlo. ¡Suerte!\n")

while intentos_realizados < intentos_maximos and not adivinado:
    intentos_restantes = intentos_maximos - intentos_realizados
    print(f"--- Turno {intentos_realizados + 1} de {intentos_maximos} (Te quedan {intentos_restantes}) ---")
    estimacion = int(input("Escribe tu número: "))
    match estimacion:
        case _ if estimacion < 0 or estimacion > 100:
            print("⚠️ Número fuera de rango. Debe estar entre 0 y 100. Este turno no se descontará.\n")
            continue
        case _ if estimacion == numero_secreto:
            intentos_realizados += 1
            historial_intentos.append(estimacion)
            adivinado = True
            print(f"\n🎉 ¡INCREÍBLE, {nombre_jugador.upper()}! Adivinaste el número {numero_secreto} en {intentos_realizados} intentos.")
        case _ if estimacion < numero_secreto:
            intentos_realizados += 1
            historial_intentos.append(estimacion)
            print("📈 Incorrecto. El número secreto es MAYOR.\n")
        case _:
            intentos_realizados += 1
            historial_intentos.append(estimacion)
            print("📉 Incorrecto. El número secreto es MENOR.\n")

if not adivinado:
    print(f"\n💀 ¡GAME OVER! Se agotaron tus {intentos_maximos} intentos.")
    print(f"El número secreto era: {numero_secreto}")

print("\n=================================================\n            RESUMEN DE TUS INTENTOS\n=================================================")
for turno, numero_probado in enumerate(historial_intentos, start=1):
    print(f"   Intento #{turno}: probaste el {numero_probado}")