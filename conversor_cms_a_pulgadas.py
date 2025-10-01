# Paso 1: Solicitar al usuario las medidas de la pieza del muebles en cms
   
medida_cms = float(input(" Por favor, ingrese la medida de la pieza en centimetros: "))

# Paso 2:  Convertir las medidas de centimetros a pulgadas
 
medida_en_pulgadas = medida_cms / 2.54

 # Paso3:  Mostrar las medidas convertidas en pulgadas al usuario
print("Las medidas en pulgadas de la pieza ingresada son: ", medida_en_pulgadas)

