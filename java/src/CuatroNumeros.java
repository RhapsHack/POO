import java.util.Scanner;
public class CuatroNumeros {
    public static void main(String[] args){
        Scanner lector = new Scanner(System.in);
        System.out.println("dame 4 numeros");
        System.out.print("numero 1: ");
        int Numero1= lector.nextInt();
        System.out.print("numero 2: ");
        int Numero2= lector.nextInt();
        System.out.print("numero 3: ");
        int Numero3= lector.nextInt();
        System.out.print("numero 4: ");
        int Numero4= lector.nextInt();

        if(Numero1>Numero2 && Numero1>Numero3 && Numero1>Numero4)
            System.out.printf("el numero %d es el mas alto",Numero1);
        if(Numero2>Numero1 && Numero2>Numero3 && Numero2>Numero4)
            System.out.printf("el numero %d es el mas alto",Numero2);
        if(Numero3>Numero2 && Numero3>Numero1 && Numero3>Numero4)
            System.out.printf("el numero %d es el mas alto",Numero3);
        if(Numero4>Numero2 && Numero4>Numero1 && Numero4>Numero1)
            System.out.printf("el numero %d es el mas alto",Numero4);



    }

}

