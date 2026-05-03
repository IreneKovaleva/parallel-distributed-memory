import java.io.*;
import java.net.ServerSocket;
import java.net.Socket;

public class Helper {
    public static void main(String[] args) throws IOException {
        int port = Integer.parseInt(args[0]);
        File logFile = new File("ipc_log.txt");

        try (ServerSocket serverSocket = new ServerSocket(port)) {
            while (true) {
                try (Socket clientSocket = serverSocket.accept();
                     BufferedReader in = new BufferedReader(new InputStreamReader(clientSocket.getInputStream()));
                     PrintWriter out = new PrintWriter(clientSocket.getOutputStream(), true)) {

                    String input = in.readLine();
                    if (input == null || input.equals("STOP")) break;

                    try (FileWriter fw = new FileWriter(logFile, true);
                         BufferedWriter bw = new BufferedWriter(fw)) {
                        bw.write("Socket: " + input);
                        bw.newLine();
                    }

                    out.println(input);
                }
            }
        }
    }
}
