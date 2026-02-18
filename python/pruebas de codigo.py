lugares_auto_chico=2
lugares_autos_grandes=2
validar=True
while validar==True:
    opcion=int(input("ingresa el numero de opcion que quieras ingresar "))
    if opcion==1:
        solicitar_disponibilidad=int(input("disponibilidad de auto 1)grandes 2)chicos "))
        if solicitar_disponibilidad==1:
            print("lugares grandes= ",lugares_autos_grandes)
        else:
            print("lugares chicos= ", lugares_auto_chico)