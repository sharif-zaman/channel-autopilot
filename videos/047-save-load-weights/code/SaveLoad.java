import java.io.*;
import java.nio.file.*;
import java.util.*;

public class SaveLoad {
    static final int MAGIC = 0x4C4C4D31;               // "LLM1"

    static void save(double[][] w, Path file) throws IOException {
        try (DataOutputStream out = new DataOutputStream(
                new BufferedOutputStream(Files.newOutputStream(file)))) {
            out.writeInt(MAGIC);
            out.writeInt(w.length);
            out.writeInt(w[0].length);
            for (double[] row : w)
                for (double x : row) out.writeDouble(x);
        }
    }

    static double[][] load(Path file) throws IOException {
        try (DataInputStream in = new DataInputStream(
                new BufferedInputStream(Files.newInputStream(file)))) {
            if (in.readInt() != MAGIC)
                throw new IOException("not a weights file");
            double[][] w = new double[in.readInt()][in.readInt()];
            for (double[] row : w)
                for (int j = 0; j < row.length; j++) row[j] = in.readDouble();
            return w;
        }
    }

    public static void main(String[] args) throws IOException {
        Random rnd = new Random(11);
        double[][] w = new double[12][12];
        for (double[] row : w)
            for (int j = 0; j < 12; j++) row[j] = rnd.nextGaussian();

        Path file = Files.createTempFile("weights", ".bin");
        save(w, file);
        System.out.println("saved " + 12 * 12 + " numbers, "
            + Files.size(file) + " bytes");
        double[][] back = load(file);
        boolean same = Arrays.deepEquals(w, back);
        System.out.println("loaded weights equal: " + same);

        Path junk = Files.createTempFile("junk", ".bin");
        Files.writeString(junk, "this is just some text, not weights");
        try {
            load(junk);
        } catch (IOException e) {
            System.out.println("bad file rejected: " + e.getMessage());
        }
        Files.delete(file);
        Files.delete(junk);
    }
}
