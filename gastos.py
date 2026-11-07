
print("=== Control de gastos ===")

monto = float(input("¿Cuanto gastaste?"))
categoria = input("¿En que categoria? (comida, transporte, etc.)")
descripcion = input("Descripcion: ")

print()
print("Registraste:")
print(f" Monto: ${monto:.2f}")
print(f"Categoria: {categoria}")
print(f" Descripcion: {descripcion}")
