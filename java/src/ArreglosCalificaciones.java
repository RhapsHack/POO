import java.util.Scanner;
public class ArreglosCalificaciones {
    public static void main(String[] args){
        Scanner lector= new Scanner(System.in);
        int cont;
        double Califitotal=0;
        double califi;
        double [] califs;
        int numcalif;
        System.out.println("cuantas calificaciones son?:");
        numcalif= lector.nextInt();
        califs=new double[numcalif];
        for(cont=0;cont<numcalif;cont+=1) {
            System.out.printf("dame la calificacion %d :",cont+1);
            califi = lector.nextDouble();
            califs[cont]=califi;
        }
        for(int x=0; x<numcalif;x+=1)
            Califitotal+=califs[x];
        Califitotal/=5;
        System.out.printf("el promedio es %.2f",Califitotal);
    }
}
