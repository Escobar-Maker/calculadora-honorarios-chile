print("CALCULADORA DE HONORARIOS CHILE")

liquido = float(input("Ingresa el monto líquido deseado (sin puntos ni comas):"))

retencion = 0.1525

bruto = liquido / (1 - retencion)
monto_retencion = bruto * retencion

print("\n--- RESULTADO ---")
print(f"Monto bruto a emitir: ${bruto:.0f}")
print(f"Retención (15.25%): ${monto_retencion:.0f}")
print(f"Recibirás líquido: ${liquido:.0f}")