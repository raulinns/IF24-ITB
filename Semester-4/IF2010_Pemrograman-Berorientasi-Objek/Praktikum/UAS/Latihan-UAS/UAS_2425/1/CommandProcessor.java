import java.util.List;
import java.util.Stack;
import java.util.ArrayList;

/**
 * Sebuah prosesor generik yang mengeksekusi perintah dan mengelola riwayat
 * untuk fungsionalitas undo.
 */
public class CommandProcessor<T extends Command> {

    private final Stack<T> commandHistory;

    public CommandProcessor() {
        commandHistory = new Stack<>();
    }

    /**
     * Memproses command dan menyimpannya ke dalam history stack.
     * 
     * @param command Perintah yang akan diproses.
     * @throws InvalidCommandException jika command adalah null dengan pesan
     *                                 "Command
     *                                 tidak boleh null"
     */
    public void processCommand(T command) throws InvalidCommandException {
        // TODO:
        // 1. Jika command bernilai null, lempar InvalidCommandException
        //    dengan pesan "Command tidak boleh null".
        // 2. Jalankan command menggunakan execute().
        // 3. Simpan command ke commandHistory.
    }

    /**
     * Membatalkan perintah terakhir dengan mengeluarkannya (pop) dari history
     * stack. Mencetak pesan "Undo: <perintah terakhir>"
     * Contoh:
     * 
     * Undo: DrawShapeCommand{shape='circle'}
     * 
     * @throws InvalidCommandException jika history stack kosong dengan pesan
     *                                 "Riwayat command kosong"
     */
    public void undoLastCommand() throws InvalidCommandException {
        // TODO:
        // 1. Jika commandHistory kosong, lempar InvalidCommandException
        //    dengan pesan "Riwayat command kosong".
        // 2. Keluarkan command terakhir dari commandHistory.
        // 3. Cetak "Undo: <command terakhir>".
    }

    /**
     * Memproses sekumpulan perintah dari sebuah list.
     * Mencetak pesan "Memproses Kumpulan Perintah" sebelum memproses perintah dan
     * "Pemrosesan Batch Selesai" setelah selesai.
     * 
     * @param commands Sebuah list perintah yang akan diproses.
     * @throws InvalidCommandException Pada pengecekan awal, jika list commands
     *                                 kosong dengan pesan "List
     *                                 command kosong"
     */
    public void processAll(List<? extends T> commands) throws InvalidCommandException {
        // TODO:
        // 1. Cetak "Memproses Kumpulan Perintah".
        // 2. Jika commands kosong, lempar InvalidCommandException
        //    dengan pesan "List command kosong".
        // 3. Proses setiap command seperti processCommand:
        //    jalankan execute(), lalu simpan ke commandHistory.
        // 4. Cetak "Pemrosesan Batch Selesai".
    }

    /**
     * Mencari semua perintah dalam history stack yang merupakan instance dari
     * tipe yang diberikan.
     * 
     * @param type Kelas yang mewakili tipe perintah yang dicari.
     * @return Sebuah List berisi perintah yang cocok dengan tipe yang diberikan.
     */
    public List<T> findCommandsByType(Class<? extends T> type) {
        // TODO:
        // 1. Buat ArrayList kosong untuk menampung hasil.
        // 2. Telusuri commandHistory.
        // 3. Tambahkan command yang tipenya sama dengan parameter type.
        // 4. Kembalikan list hasil.
        return new ArrayList<T>();
    }

    /**
     * Mendapatkan ukuran history stack.
     * 
     * @return Jumlah perintah dalam history stack.
     */
    public int getHistorySize() {
        return commandHistory.size();
    }
}
