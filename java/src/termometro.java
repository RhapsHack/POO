public class termometro {
    public static void main(String[] args) {
        for (int x = -10; x < 75; x += 5) {
            double celcius=((x-32)/1.8);
            System.out.printf("grados Fahrenheit= %d grados celcius= %.2f ",x,celcius);
            System.out.println();

        }
    }
}
