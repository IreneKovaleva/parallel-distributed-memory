import java.io.*;
import java.nio.MappedByteBuffer;
import java.nio.channels.FileChannel;

public class Helper {
    public static void main(String[] args) throws IOException, InterruptedException {
        File file = new File("shared.dat");
        File logFile = new File("ipc_log.txt");

        try (RandomAccessFile raf = new RandomAccessFile(file, "rw");
             FileChannel channel = raf.getChannel()) {
            
            MappedByteBuffer buffer = channel.map(FileChannel.MapMode.READ_WRITE, 0, 1024);

            while (true) {
                byte status = buffer.get(0);

                if (status == 1) {
                    int number = buffer.getInt(1);
                    
                    try (FileWriter fw = new FileWriter(logFile, true);
                         BufferedWriter bw = new BufferedWriter(fw)) {
                        bw.write("SharedMem: " + number);
                        bw.newLine();
                    }

                    buffer.put(0, (byte) 2);
                } else if (status == 3) {
                    break;
                }

                Thread.sleep(0, 100);
            }
        }
    }
}
