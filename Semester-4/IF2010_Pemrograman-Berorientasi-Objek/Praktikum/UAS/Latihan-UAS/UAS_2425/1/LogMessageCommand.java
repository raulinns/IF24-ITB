public class LogMessageCommand implements Command {
    private final String message;

    public LogMessageCommand(String message) {
        this.message = message;
    }

    /**
     * Mencetak pesan:
     * "LOG: <message>"
     */
    @Override
    public void execute() {
        // TODO: Cetak "LOG: <message>".
    }

    @Override
    public String toString() {
        // TODO: Kembalikan format persis:
        // LogMessageCommand{message='<message>'}
        return "";
    }
}
