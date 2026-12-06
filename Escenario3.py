# ESCENARIO 3: Corregido Jhorffan Smith Castaño Duran 
monitoreo = True
nivel = 20
contador = 0  # Controlar cuántas veces se repite el ciclo
while monitoreo: #Ordenamos jerarquicamente bucle while
 if nivel == 0 or nivel == 100: #Se da un espacio al if para su correcta indentacion
  print("ERROR: Falla de lectura del sensor") #Ingresamos la impresion al condicional if
  monitoreo = False #Se ingresa esta linea al condicional if
 elif  nivel < 15: #Se le da el mismo orden jerarquico del if, ya que es el condicional que no ha terminado
  print("Control: Bomba encendida - Nivel bajo") 
  nivel += 10 #Aumentamos la velocidad de llenado
 elif nivel >= 15 and nivel <= 85: 
  print("Control: Operación hidráulica normal") #Se ingresa comando de impresion al condicional
  nivel += 5 
 else: # Se termina de manera correcta el condicional if-elif-else
  print("Control: Bomba apagada - Tanque lleno") #Indentamos la impresion y la accion del else
 nivel -= 6 #Aumentamos la forma de descenso para vaciar el tanque rapidamente

 contador += 1
 if contador > 20:  # detener el ciclo después de 20 iteraciones para evitar bucle infinito
  print("Deteniendo ciclo después de 20 iteraciones")
  monitoreo = False
print("Ciclo Terminado")
  