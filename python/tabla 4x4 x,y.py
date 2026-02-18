c1=[]
c2=[]
c3=[]
c4=[]
contc1=0
contc2=0
contc3=0
contc4=0

for x in range(6):
    R=5
    while R<1 or R> 4:
        R=int(input("en que columna desea ingresar x (1,2,3,4): "))
        if R<1 or R>4:
            print("columna invalida, intente de nuevo")
        if contc1==3 and R==1:
            print("columna llena, intente de nuevo")
            R=5
        if contc2==3 and R==2:
            print("columna llena, intente de nuevo")
            R=5
        if contc3==3 and R==3:
            print("columna llena, intente de nuevo")
            R=5
        if contc4==3 and R==4:
            print("columna llena, intente de nuevo")
            R=5
        
    if R==1:
        c1.append("x")
        contc1=contc1+1
    elif R==2:
        c2.append("x")
        contc2=contc2+1
    elif R==3:
        c3.append("x")
        contc3=contc3+1
    else:
        c4.append("x")
        contc4=contc4+1
    
    R=5
    while R<1 or R> 4:
        R=int(input("en que columna desea ingresar y (1,2,3,4): "))
        if R<1 or R>4:
            print("columna invalida, intente de nuevo")
        if contc1==3 and R==1:
            print("columna llena, intente de nuevo")
            R=5
        if contc2==3 and R==2:
            print("columna llena, intente de nuevo")
            R=5
        if contc3==3 and R==3:
            print("columna llena, intente de nuevo")
            R=5
        if contc4==3 and R==4:
            print("columna llena, intente de nuevo")
            R=5

    if R==1:
        c1.append("y")
        contc1=contc1+1
    elif R==2:
        c2.append("y")
        contc2=contc2+1
    elif R==3:
        c3.append("y")
        contc3=contc3+1
    else:
        c4.append("y")
        contc4=contc4+1
    

c1.reverse()
c2.reverse()
c3.reverse()
c4.reverse()
for i in range(3):
    print(c1[i],c2[i],c3[i],c4[i])
