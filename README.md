Web Fuzzer & Descubridor de Directorios (Directory Brute-Forcer)

Un script en Python diseñado para la fase de enumeración web. Utiliza la librería `requests` para realizar ataques de diccionario (fuzzing) contra un servidor objetivo, descubriendo directorios ocultos, paneles de administración y archivos sensibles que no están enlazados públicamente.

Características
* **Análisis de Estado HTTP:** Identifica directorios accesibles (Código `200 OK`) y directorios existentes pero restringidos (Código `403 Forbidden`).
* **Fuzzing Rápido:** Implementación de peticiones GET optimizadas con manejo de *timeouts* para escaneos ágiles.
* **Manejo de Excepciones:** Ignora caídas de conexión o rechazos del servidor para no interrumpir el flujo del escaneo.

Requisitos
Requiere la librería `requests` para gestionar las peticiones HTTP.
pip install requests

Uso
Abre el script fuzzer_web.py.

Configura la variable objetivo con la URL base del servidor a auditar (ej. http://192.168.1.1).

(Opcional) Amplía la lista diccionario_prueba con tus propias palabras clave o integra la lectura de un archivo .txt externo (como SecLists).

Ejecuta la herramienta: python fuzzer_web.py

Entorno de Pruebas
Ideal para Web Penetration Testing. Este script fue desarrollado y validado auditando interfaces locales de hardware de red y servidores web de prueba alojados en placas de desarrollo y laboratorios controlados de hacking ético.

Aviso Legal
Herramienta creada con fines educativos. Utilícese únicamente en infraestructuras propias o donde se cuente con permiso explícito para realizar pruebas de penetración.