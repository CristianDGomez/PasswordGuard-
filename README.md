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

---

## 🛠 Instalación

1. Clonar el repositorio:


2. Ingresar a la carpeta:


3. (Opcional) Crear entorno virtual:


4. Instalar dependencias:


5. Ejecutar:


---

## 📁 Estructura del proyecto


---

## 📝 Buenas prácticas implementadas (OWASP)

Este proyecto incorpora lineamientos básicos del estándar **OWASP ASVS**:

### ✔ Control de contraseñas
- Rechazo de patrones conocidos (`1234`, `admin`, `password`)  
- Recomendación de longitud mínima de 12 caracteres  
- Incentivo a usar símbolos, números, mayúsculas y minúsculas  

### ✔ Recomendaciones para usuarios
- Evitar contraseñas repetidas  
- Evitar información personal  
- Uso de gestores de contraseñas  
- Actualización periódica  

### ✔ Preparado para integración futura:
- API HaveIBeenPwned (HIBP)  
- Hashing utilizando SHA-256  
- Verificador de políticas empresariales NIST o ISO 27001  

---

## 🖼 Capturas (opcional)

Puedes agregar imágenes aquí:


---

## 🧑‍💻 Autor

**Cristian David Gómez Arcila**  
📧 cristian.dgarcila@gmail.com  
📧 servitec.cristiand@gmail.com  
💼 GitHub: https://github.com/CristianDGomez  

---

## 📄 Licencia

Este proyecto está bajo la licencia MIT.  
Eres libre de modificarlo, usarlo y distribuirlo con fines educativos o profesionales.

---


