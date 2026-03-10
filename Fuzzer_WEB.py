import requests
import sys

def buscar_directorios(url_base, lista_palabras):
    print(f"\n[*] Iniciando fuzzing web en: {url_base}")
    print("[*] Buscando directorios y archivos ocultos...")
    print("-" * 50)
    
    directorios_encontrados = []
    
    # Asegurarnos de que la URL termina con '/'
    if not url_base.endswith('/'):
        url_base += '/'

    for palabra in lista_palabras:
        # Construimos la URL completa a probar
        url_prueba = url_base + palabra
        
        try:
            # Hacemos una petición GET rápida
            respuesta = requests.get(url_prueba, timeout=2)
            
            # Si el servidor responde con un código 200 (OK), el directorio existe!
            if respuesta.status_code == 200:
                print(f"[+] ENCONTRADO (200 OK): {url_prueba}")
                directorios_encontrados.append(url_prueba)
            # Si responde con 403 (Forbidden), existe pero está bloqueado (¡dato útil!)
            elif respuesta.status_code == 403:
                print(f"[!] PROHIBIDO (403): {url_prueba}")
                
        except requests.exceptions.RequestException:
            # Si hay un error de conexión, simplemente lo ignoramos y seguimos
            pass

    print("-" * 50)
    print(f"[*] Escaneo finalizado. Se encontraron {len(directorios_encontrados)} rutas públicas.")
    return directorios_encontrados

# --- Ejecución ---
if __name__ == "__main__":
    # URL objetivo (¡Pruébalo contra tu propio servidor local o router!)
    # Ejemplo: "http://192.168.1.254"
    objetivo = "http://192.168.19.128" 
    
    # Un "diccionario" pequeñito para la prueba. En la vida real, se usan archivos de texto con miles de palabras.
    diccionario_prueba = [
        "admin", "login", "wp-admin", "config", 
        "backup", "api", "test", "robots.txt", "phpmyadmin"
    ]
    
    buscar_directorios(objetivo, diccionario_prueba)