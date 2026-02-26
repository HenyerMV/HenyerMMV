#En el proceso de mejora del sistema de inventario, se necesita incorporar una funcionalidad que permita registrar nuevas categorías de productos. Para ello, el sistema debe solicitar al usuario el nombre de la categoría y asegurarse de que tenga una longitud adecuada para mantener la coherencia en la base de datos. Solo se aceptarán nombres que no sean demasiado cortos ni excesivamente largos, considerando que deben tener entre 5 y 12 caracteres.

#Además, con el fin de estandarizar los registros, el nombre ingresado debe almacenarse completamente en letras mayúsculas. Si el nombre cumple con las condiciones establecidas, el sistema informará que la categoría fue registrada exitosamente incluyendo el nombre transformado; en caso contrario, notificará que el nombre ingresado no es válido por su longitud.

nombre = input("Ingrese el nombre de la categoría: ")

if 5 <= len(nombre) <= 12:
    print("Categoría registrada exitosamente")
else:
    print("Nombre no válido: la longitud debe estar entre 5 y 12 caracteres.")

#Como parte del Sistema de Gestión de Biblioteca, es necesario procesar automáticamente las opiniones que los lectores dejan sobre los libros antes de almacenarlas en la base de datos. Cuando el usuario ingresa su opinión, el sistema debe depurar el texto eliminando los espacios en blanco innecesarios que puedan aparecer al inicio o al final.

#Posteriormente, debe analizar el contenido para identificar cuántas veces se menciona la palabra “recomiendo”, ya que esta servirá como indicador de valoración positiva. Finalmente, para mantener uniformidad en los registros, todo el texto debe convertirse a letras minúsculas antes de guardarse.

#Al finalizar el proceso, el sistema mostrará la versión limpia de la opinión junto con el número de veces que aparece la palabra clave.

opinion = input("Ingrese su opinión sobre el libro: ")

opinion_limpia = opinion.strip()
conteo = opinion_limpia.lower().count("recomiendo")
opinion_final = opinion_limpia.lower()

print(f"\nOpinión procesada: {opinion_final}")
print(f"Veces que aparece 'recomiendo': {conteo}")

#Durante el registro de nuevos libros en el sistema, se debe validar cuidadosamente el código de identificación ingresado. El sistema solicitará dich

#o código y verificará que comience con la secuencia “LIB-”, que identifica los registros oficiales de la plataforma.

#Si el código presenta un prefijo diferente, deberá corregirse automáticamente reemplazándolo por el prefijo oficial. Una vez garantizado este formato inicial, el sistema deberá comprobar que la parte restante del código tenga exactamente 10 o 13 caracteres, cumpliendo con los estándares establecidos para su almacenamiento.

#Solo aquellos códigos que respeten estas condiciones podrán considerarse válidos dentro del sistema.



codigo = input("Ingrese el código del libro: ")

if not codigo.startswith("LIB-"):
    parte_restante = codigo[codigo.find("-")+1:] if "-" in codigo else codigo
    codigo = "LIB-" + parte_restante

parte_id = codigo[4:]

if len(parte_id) == 10 or len(parte_id) == 13:
    print(f"Código válido: {codigo}")
else:
    print(f"Código no válido. La parte del identificador tiene {len(parte_id)} caracteres, debe tener 10 o 13.")