public class DrawShapeCommand implements Command {
    private final String shape;

    public DrawShapeCommand(String shape) {
        this.shape = shape;
    }

    /**
     * Mencetak pesan:
     * "Menggambar <shape>"
     */
    @Override
    public void execute() {
        // TODO: Cetak "Menggambar <shape>".
    }

    @Override
    public String toString() {
        // TODO: Kembalikan format persis:
        // DrawShapeCommand{shape='<shape>'}
        return "";
    }
}
