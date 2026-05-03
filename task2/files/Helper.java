import java.io.*;
import java.nio.file.*;

public class Helper {
    public static void main(String[] args) throws IOException, InterruptedException {
        File requestFile = new File("request.txt");
        File responseFile = new File("response.txt");
        File requestReady = new File("request.ready");
        File responseReady = new File("response.ready");
        File logFile = new File("ipc_log.txt");

        while (true) {
            while (!requestReady.exists()) {
                Thread.sleep(1);
            }

            String input = Files.readString(requestFile.toPath()).trim();
            requestReady.delete();

            if (input.equals("STOP")) break;

            try (FileWriter fw = new FileWriter(logFile, true);
                 BufferedWriter bw = new BufferedWriter(fw)) {
                bw.write("File: " + input);
                bw.newLine();
            }

            Files.writeString(responseFile.toPath(), input);
            responseReady.createNewFile();
        }
    }
}
