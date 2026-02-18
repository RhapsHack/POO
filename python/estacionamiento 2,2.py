lg={"Ag1":0,"Ag2":0}
lch={"Ach1":0,"Ach2":0}
cont_g=2
cont_ch=2
abierto=True

def ent(lg,lch,cont_g,cont_ch):
    
    if (cont_ch>=0 and cont_ch<3) or (cont_g>=0 and cont_g<3):
        select=int(input("que tipo de carro va a ingresar?: 1=grande 2=chico :"))
        if select==1:
            cont_g-=1
            if cont_g==1:
                lg["Ag1"]=int(input("a que hora entra el coche?: "))
            elif cont_g==0:
                lg["Ag2"]=int(input("anque hora entra el coche?: "))
        
            
        
        elif select==2:
            cont_ch-=1
            if cont_ch==1:
                lch["Ach1"]=int(input("a que hora entra en coche?: "))
            elif cont_ch==0:
                lch["Ach2"]=int(input("a que hora entraria el coche?: "))
        else:
            print("numero no valido")

def sal(lg,lch,cont_g,cont_ch):
    if cont_ch==2 and cont_g==2:
        print("no hay autos")
    else:
        back=int(input("que auto va a salir 1=grande 2=chico: "))
        if back==1:
            if cont_g<3:
                if cont_g==1:
                    cont_g+=1
                    hour_back=int(input("cual es la hora de salida del auto?: "))
                    pagar=lg["Ag1"]-hour_back
                    print("su total a pagar es de ",pagar,"$")
                    lg["Ag1"]=0
                elif cont_g==2:
                    cont_g+=1
                    hour_back=int(input("cual es la hora de salida del auto?: "))
                    pagar=lg["Ag2"]-hour_back
                    print("su total a pagar es de ",pagar,"$")
                    lg["Ag2"]=0
            else:
                print("no hay espacios suficientes para autos grandes ")
        if back==2:
            if cont_ch<3:
                if cont_g==1:
                    cont_ch+=1
                    hour_back=int(input("cual es la hora de salida del auto?: "))
                    pagar=lch["Ag1"]-hour_back
                    print("su total a pagar es de ",pagar,"$")
                    lch["Ach1"]=0
                elif cont_g==2:
                    cont_ch+=1
                    hour_back=int(input("cual es la hora de salida del auto?: "))
                    pagar=lch["Ach2"]-hour_back
                    print("su total a pagar es de ",pagar,"$")
                    lch["Ach2"]=0
            else:
                print("no hay espacios suficientes para autos chicos ")

while abierto==True:
    print("1.- entrada" )
    print("2.-salida")
    print("3....-salir del sistema")
    print("lugares chicos ",cont_ch)
    print("lugares grandes", cont_g)
    x=int(input("que accion quieres realizar? "))
    if x==1:
        ent(lg,lch,cont_g,cont_ch)
    elif x==2:
        sal(lg,lch,cont_g,cont_ch)
    else:
        abierto=False






