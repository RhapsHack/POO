lugares_auto_chico=2
lugares_autos_grandes=2
lugar_grande_1=True
ingreso_auto_grande_1=0
lugar_grande_2=True
ingreso_auto_grande_2=0
lugar_chico_1=True
ingreso_auto_chico_1=0
lugar_chico_2=True
ingreso_auto_chico_2=0
abierto=True
while abierto==True:
    print("1)consultar disponibles")
    print("2)ingresar auto")
    print("3)dar salida a un auto")
    print("4)salir")
    #validar al rato
    
    opcion=int(input("ingresa el numero de opcion que quieras ingresar "))
    #opcion 1, ver autos disponibles
    if opcion==1:
        solicitar_disponibilidad=int(input("disponibilidad de auto 1)grandes 2)chicos "))
        if solicitar_disponibilidad==1:
            print("lugares grandes= ",lugares_autos_grandes)
        else:
            print("lugares chicos= ", lugares_auto_chico)
    #opcion 2, ingreso de autos
    elif opcion==2:
        solicitar_tipo_auto=int(input("que tipo de auto va a ingresar 1)grande 2)chico : "))
        #ingreso un auto grande
        if solicitar_tipo_auto==1:
            #leer la cantidad de autos disponibles
            if lugares_autos_grandes==2 or lugares_autos_grandes==1:
                print("lugares disponibles = ",lugares_autos_grandes)
                lugares_autos_grandes-=1
                if lugar_grande_1==True:
                    lugar_grande_1=False
                    ingreso_auto_grande_1=int(input("hora de ingreso del auto grande 1:  "))
                else:
                    lugar_grande_2=False
                    ingreso_auto_grande_2=int(input("hora ingreso de auto grande 2: "))
            else:
                print("no hay lugares disponibles")
        else:
            if lugares_auto_chico==2 or lugares_auto_chico==2:
                print("autos disponibles chicos ",lugares_auto_chico)
                lugares_auto_chico-=1
                



        
    
