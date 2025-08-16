import random

def obtener_eleccion_computadora():
    opciones = ["piedra", "papel", "tijera"]
    return random.eleccion(opciones)

def determinar_ganador(jugador, computadora):
    if jugador == computadora:
        return "empate"
    elif (jugador == "piedra" and computadora == "tijera") or \
         (jugador == "papel" and computadora == "piedra") or \
         (jugador == "tijera" and computadora == "papel"):
        return "jugador"
    else:
        return "computadora"

# Marcadores
ronda = 1
puntos_jugador = 0
puntos_computadora = 0

print("🎮 ¡Bienvenido a Piedra, Papel o Tijera!")
print("🕹️ Juega 3 rondas contra la computadora.\n")

while ronda <= 3:
    print(f"--- Ronda {ronda} ---")
    jugador = input("Elige piedra, papel o tijera: ").lower()

    if jugador not in ["piedra", "papel", "tijera"]:
        print("❌ Opción no válida. Intenta de nuevo.\n")
        continue

    computadora = obtener_eleccion_computadora()
    print(f"La computadora eligió: {computadora}")

    resultado = determinar_ganador(jugador, computadora)

    if resultado == "empate":
        print("🤝 ¡Es un empate!\n")
    elif resultado == "jugador":
        print("✅ ¡Ganaste esta ronda!\n")
        puntos_jugador += 1
    else:
        print("❌ La computadora ganó esta ronda.\n")
        puntos_computadora += 1

    ronda += 1

# Resultado final
print("🎯 Resultado final:")
print(f"Tú: {puntos_jugador} | Computadora: {puntos_computadora}")

if puntos_jugador > puntos_computadora:
    print("🏆 ¡Ganaste la partida!")
elif puntos_jugador < puntos_computadora:
    print("💻 La computadora ganó la partida.")
else:
    print("⚖️ ¡Empate en la partida!")
