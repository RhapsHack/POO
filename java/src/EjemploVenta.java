public class EjemploVenta {
    public static void main(String[] args){
        venta venta1;
        venta1= new venta();
        venta1.cantidad=10;
        venta1.nombreArt="papitas";
        venta v2;
        v2=new venta();
        v2.nombreArt="hamburguesa";
        System.out.println(v2.nombreArt);
    }
}
