import java.lang.reflect.Field;
import java.lang.reflect.Method;
import java.util.Scanner;

public class ReflectionCalculator {
    public static void main(String[] args) throws Exception {
        Scanner sc = new Scanner(System.in);

        // Input case
        int tc = sc.nextInt();

        // Input 2 buah angka (a dan b)
        int a = sc.nextInt(), b = sc.nextInt();
        sc.close();

        // Reflection
        Calculator c = new Calculator();
        Integer res = 0;
        Double resd = 0.0;

        switch (tc) {
            case 1:
                // TODO: Gunakan reflection untuk memanggil method add(int, int).
                // Simpan return value ke variabel res.
                break;
            case 2:
                // TODO: Gunakan reflection untuk memanggil method subtract(int, int).
                // Simpan return value ke variabel res.
                break;
            case 3:
                // TODO: Gunakan reflection untuk memanggil method multiply(int, int).
                // Simpan return value ke variabel res.
                break;
            case 4:
                // TODO: Gunakan reflection untuk memanggil method divide(int, int)
                // dengan precision default dari Calculator. Simpan return value ke resd.
                break;
            case 5:
                // TODO:
                // 1. Gunakan reflection untuk mengambil field private precision.
                // 2. Ubah nilainya menjadi 3 pada objek c.
                // 3. Gunakan reflection untuk memanggil method divide(int, int).
                // 4. Simpan return value ke resd.
                break;
            default:
                break;
        }
    }
}
