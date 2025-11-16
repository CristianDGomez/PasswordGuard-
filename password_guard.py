import re

def password_strength(password: str):
    score = 0
    feedback = []

    # Length
    if len(password) >= 12:
        score += 25
    elif len(password) >= 8:
        score += 15
    else:
        feedback.append("La contraseña es demasiado corta. Usa al menos 12 caracteres.")

    # Upper & lower case
    if re.search(r'[A-Z]', password) and re.search(r'[a-z]', password):
        score += 20
    else:
        feedback.append("Agrega mayúsculas y minúsculas para mayor complejidad.")

    # Numbers
    if re.search(r'\d', password):
        score += 15
    else:
        feedback.append("Incluye números para fortalecer la contraseña.")

    # Symbols
    if re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
        score += 20
    else:
        feedback.append("Agrega símbolos especiales (%, $, #, !) para mejorar la seguridad.")

    # Common patterns
    common = ["1234", "password", "qwerty", "admin"]
    if any(c in password.lower() for c in common):
        score -= 20
        feedback.append("Evita contraseñas comunes o patrones predecibles.")

    # Final result
    strength = min(max(score, 0), 100)

    return strength, feedback


if __name__ == "__main__":
    pwd = input("Ingresa una contraseña para evaluar: ")
    score, notes = password_strength(pwd)

    print(f"\nPuntaje total: {score}/100")

    if notes:
        print("\nRecomendaciones:")
        for n in notes:
            print(f"- {n}")
    else:
        print("\n¡Excelente! Tu contraseña es muy segura.")
