import json
import os

ARCHIVO = "gastos.json"

def cargar_gastos():
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def guardar_gastos(gastos):
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        json.dump(gastos, f, ensure_ascii=False, indent=2)


print("=== Control de gastos ===")

gastos = cargar_gastos() 
while True: 
    while True:
        try:
            monto = float(input("¿Cuánto gastaste? "))
            break
        except ValueError:
            print("Eso no es un número, intenta de nuevo.")

    categoria = input("¿En que categoria? (comida, transporte, etc.)")
    descripcion = input("Descripcion: ")
    
    gasto = {"monto": monto, "categoria": categoria, "descripcion": descripcion}
    gastos.append(gasto)
    
    otro = input("¿Registrar otro gasto? (s/n) ")
    if otro.lower() != "s":
        break


guardar_gastos(gastos)

print()
print("=== Tus gastos ===")
total = 0 
for gasto in gastos: 
    print(f"- ${gasto['monto']:.2f} | {gasto['categoria']} | {gasto['descripcion']}")
    total += gasto["monto"]

print(f"Total gastado: ${total:.2f}")




    
