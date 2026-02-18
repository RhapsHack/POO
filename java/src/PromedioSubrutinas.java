import java.util.Scanner;
public class PromedioSubrutinas {
    static double [] califs;
    static double Califitotal=0;
    public static void main(String[] args){
            pedir_datos();
            promedio();
            resultados();

    }
    public static void pedir_datos() {
        int cont;
        double califi;
        int numcalif;
        Scanner lector = new Scanner(System.in);
        System.out.println("cuantas calificaciones son?:");
        numcalif = lector.nextInt();
        califs = new double[numcalif];
        for (cont = 0; cont < numcalif; cont += 1) {
            System.out.printf("dame la calificacion %d :", cont + 1);
            califi = lector.nextDouble();
            califs[cont] = califi;
        }
    }
    public static void promedio(){
            for(int x=0; x<5;x+=1)
                Califitotal+=califs[x];
            Califitotal/=5;
        }
    public static void resultados(){
            System.out.printf("el promedio es %.2f",Califitotal);
        }
    }

