
def pedir_datos():
    nombre= input('escribe el nombre de tu mascota: ')
    raza= input('ingresa la raza de tu mascota para verificar: ')
    return nombre, raza
def encontrar_datos(nombre, raza,):
    if nombre == nombre_registrado:
        print ('tu mascota esta en el sistema :D')
    elif raza == raza_registrada:
        print ('tu mascota esta en el sistema :D')
    else:
        print ('tu mascota no esta en el sistema :c ')

#datos en el sistema

nombre_registrado = 'Bailey'
raza_registrada = "Cocker"





nombre_mascota, raza_mascota = pedir_datos()
encontrar_datos(nombre_mascota, raza_mascota)