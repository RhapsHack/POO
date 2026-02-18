import java.util.Scanner;
public class Calculadora {
    public static void main(String[] args){
        int opcion;
        double num1=0;
        double num2=0;
        boolean correr=true;
        while(correr==true){
        System.out.println("1: suma");
        System.out.println("2: resta");
        System.out.println("3: multiplicacion");
        System.out.println("4: divicion");
        Scanner lector= new Scanner(System.in);
        opcion= lector.nextInt();
        if(opcion>0 && opcion<5) {
            System.out.println("escrible el primer nuemro: ");
            num1 = lector.nextDouble();
            System.out.println("escrible el segundo numero");
            num2 = lector.nextInt();
        }
        switch (opcion) {
            case 1:
                System.out.printf("%.2f + %.2f=", num1, num2);
                System.out.print(num1 + num2);
                break;
            case 2:
                System.out.printf("%.2f - %.2f=", num1, num2);
                System.out.print(num1 - num2);
                break;
            case 3:
                System.out.printf("%.2f x %.2f=", num1, num2);
                System.out.print(num1 * num2);
                break;
            case 4:
                System.out.printf("%.2f / %.2f =", num1, num2);
                System.out.print(num1 / num2);
                break;
            default:
                System.out.print("opcion no valida");
                break;
        }
        System.out.println("quieres hacer otra opreracion?: ");
        correr= lector.nextBoolean();
        }
    }
}
