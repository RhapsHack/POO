import time
import sys

def feb_14():
    
    mensaje = "  ¡Feliz 14 de Febrero!  "
    nombre = "Alan Robles" 

    
    print("\033[91m") 
    for fila in range(6):
        for col in range(7):
            if (fila == 0 and col % 3 != 0) or (fila == 1 and col % 3 == 0) or (fila - col == 2) or (fila + col == 8):
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()
    
   
    print("\033[0m")
    for x in mensaje:
        sys.stdout.write(x)
        sys.stdout.flush()
        time.sleep(0.1)
    
    print(f"\n\n--- {nombre} ---")

feb_14()