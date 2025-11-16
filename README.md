# 🔐 PasswordGuard  
**Evaluador profesional de fortaleza de contraseñas con análisis detallado y recomendaciones basadas en buenas prácticas OWASP.**

PasswordGuard es una herramienta desarrollada en Python que permite analizar la seguridad de una contraseña mediante un sistema de puntuación y una serie de validaciones técnicas. Forma parte de mi portafolio en ciberseguridad, orientado a prácticas de seguridad defensiva y buenas prácticas en protección de datos.

---

## 🚀 Características principales

- ✔ Evaluación automática de la complejidad de contraseñas  
- ✔ Sistema de puntuación de 0 a 100 basado en 5 criterios  
- ✔ Identificación de patrones débiles o comunes  
- ✔ Recomendaciones claras y accionables  
- ✔ Preparado para integrar APIs (ej: HaveIBeenPwned)  
- ✔ Código limpio, modular y fácil de mantener  

---

## 📊 Sistema de puntuación (Score Breakdown)

| Criterio                                   | Puntos |
|-------------------------------------------|--------|
| Longitud (8–11 caracteres)                | +15    |
| Longitud (12+ caracteres)                 | +25    |
| Mayúsculas y minúsculas                   | +20    |
| Inclusión de números                      | +15    |
| Inclusión de símbolos especiales          | +20    |
| Penalización por patrones comunes         | -20    |
| **Total**                                 | **100** |

---

## 🧪 Ejemplo de uso

