import math

def main():
    print("Cinemática Direta - Robô de Dois Elos (Denavit-Hartenberg)")
    # Entrada dos parâmetros
    theta1 = float(input("Digite θ1 (em graus): "))
    theta2 = float(input("Digite θ2 (em graus): "))
    a1 = float(input("Digite a1 (comprimento do elo 1): "))
    a2 = float(input("Digite a2 (comprimento do elo 2): "))

    # Converter ângulos para radianos
    theta1_rad = math.radians(theta1)
    theta2_rad = math.radians(theta2)

    # Cálculo das coordenadas do TCP
    x = a1 * math.cos(theta1_rad) + a2 * math.cos(theta1_rad + theta2_rad)
    y = a1 * math.sin(theta1_rad) + a2 * math.sin(theta1_rad + theta2_rad)

    print(f"Coordenadas do TCP: x = {x:.2f}, y = {y:.2f}")

if __name__ == "__main__":
    main()
