import os
import shutil

def organizar_imagenes(ruta):
    try:
        print("\n=== Iniciando organización ===")
        os.makedirs("images", exist_ok=True)
        movidos = 0
        
        for archivo in os.listdir(ruta):
            if archivo.lower().endswith((".jpg", ".png", ".jpeg")):
                origen = os.path.join(ruta, archivo)
                destino = os.path.join(ruta, "images", archivo)
                shutil.move(origen, destino)
                print(f"✅ Movido: {archivo}")
                movidos += 1
                
        print(f"\n🌟 ¡Listo! Se organizaron {movidos} imágenes.")
        
    except Exception as e:
        print(f"\n❌ Error grave: {e}\nRevisa la carpeta y los permisos.")

# Ejecución automática
if __name__ == "__main__":
    organizar_imagenes(os.getcwd())