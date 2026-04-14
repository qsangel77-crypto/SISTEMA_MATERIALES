print("---------------------------------------------------------")
print("+++++++++++++++++++ 3D SERVICES S.A. ++++++++++++++++++++")
print("++++++++++++ SISTEMA DE CÁLCULO DE MATERIALES +++++++++++")
print("---------------------------------------------------------")

cantidad_piezas = int(input("¿Cuántas piezas distintas componen el lote?: "))
costo_ml = float(input("Ingrese el costo de la resina por ml ($): "))

volumen_total_lote = 0.0

for i in range(cantidad_piezas):
    volumen_pieza = float(input(f"Ingrese el volumen de la pieza {i+1} (ml): "))
    volumen_total_lote += volumen_pieza

costo_total_lote = volumen_total_lote * costo_ml

print("\n--- Resumen de Producción ---")
print(f"Total de piezas: {cantidad_piezas}")
print(f"Volumen total requerido: {volumen_total_lote:.2f} ml")
print(f"Costo total del lote: ${costo_total_lote:.2f}")