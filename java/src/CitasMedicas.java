import java.util.Scanner;
public class CitasMedicas {
    public static void main(String[] args){

        int ContCitas=5;
        int RespMenu;
        String [] Nombres;
        Nombres=new String[5];
        String [] horas;
        horas=new String[5];
        horas[0]="7:00";
        horas[1]="8:00";
        horas[2]="9:00";
        horas[3]="10:00";
        horas[4]="11:00";
        String[] Motivos = new String[5];
        boolean activo=true;
        while(activo==true){
            menu();
            Scanner lector=new Scanner(System.in);
            RespMenu= lector.nextInt();
            switch (RespMenu) {
                case 1:
                    System.out.println("--- HORARIOS ---");

                    for (int x = 0; x < 5; x += 1) {
                        if (Nombres[x] == null) {
                            System.out.println((x + 1) + ") " + horas[x] + " hrs - DISPONIBLE");
                        } else {
                            System.out.println((x + 1) + ") " + horas[x] + " hrs - OCUPADO por " + Nombres[x]);
                        }
                    }
                    break;
                case 2:
                    System.out.println("--- HORARIOS ---");

                    for (int x = 0; x < 5; x += 1) {
                        if (Nombres[x] == null) {
                            System.out.println((x + 1) + ") " + horas[x] + " hrs - DISPONIBLE");
                        } else {
                            System.out.println((x + 1) + ") " + horas[x] + " hrs - OCUPADO por " + Nombres[x]);
                        }
                    }
                    System.out.print("Selecciona el numero de horario (1-5): ");
                    int seleccion = lector.nextInt();


                    if (seleccion >= 1 && seleccion <= 5) {
                        int indice = seleccion - 1;


                        if (Nombres[indice] == null) {
                            lector.nextLine();
                            System.out.print("Nombre del paciente: ");
                            Nombres[indice] = lector.nextLine();

                            System.out.print("¿Por que va?: ");
                            Motivos[indice] = lector.nextLine();

                            ContCitas = ContCitas - 1;
                            System.out.println("¡Cita agendada!");
                        } else {
                            System.out.println("Ese horario ya está ocupado.");
                        }
                    } else {
                        System.out.println("Numero invalido.");
                    }
                    break;
                case 3:
                    lector.nextLine();
                    System.out.print("Ingresa el nombre del paciente a cancelar: ");
                    String nombreBorrar = lector.nextLine();
                    boolean encontrado = false;

                    for (int x = 0; x < 5; x += 1) {

                        if (Nombres[x] != null && Nombres[x].equals(nombreBorrar)) {
                            Nombres[x] = null;
                            ContCitas = ContCitas + 1;
                            System.out.println("Cita cancelada correctamente.");
                            encontrado = true;
                        }
                    }
                    if (encontrado == false) {
                        System.out.println("No encontré cita con ese nombre.");
                    }
                    break;
                case 4:
                    activo=false;
                    System.out.println("saliendo ...");
                    break;

            }
        }

    }
    public static void menu(){
        System.out.println("1)mostrar citas disponibles");
        System.out.println("2)apartar citas");
        System.out.println("3)cancelar citas");
        System.out.println("4)salir del programa");
    }
}
