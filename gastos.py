
print("=== Control de gastos ===")

gastos = []


while True: 
    monto = float(input("¿Cuanto gastaste?"))
    categoria = input("¿En que categoria? (comida, transporte, etc.)")
    descripcion = input("Descripcion: ")
    
    gasto = {"monto": monto, "categoria": categoria, "descripcion": descripcion}
    gastos.append(gasto)
    
    otro = input("¿Registrar otro gasto? (s/n) ")
    if otro.lower() != "s":
        break


print()
print("=== Tus gastos ===")
total = 0 
for gasto in gastos: 
    print(f"- ${gasto['monto']:.2f} | {gasto['categoria']} | {gasto['descripcion']}")
    total += gasto["monto"]

print(f"Total gastado: ${total:.2f}")




    
