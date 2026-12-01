
import java.util.Scanner;

public class Main {

    static void gravity(char[][] box) {
        int m = box.length;
        int n = box[0].length;

        for (int j = 0; j < n; j++) {
            int pos = m - 1;

            for (int i = m - 1; i >= 0; i--) {
                if (box[i][j] == '*') {
                    box[i][j] = '.';
                    box[pos][j] = '*';
                    pos--;
                }
            }
        }
    }

    static char[][] rotateLeft(char[][] box) {
        int m = box.length;
        int n = box[0].length;
        char[][] result = new char[n][m];

        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                result[n - 1 - j][i] = box[i][j];
            }
        }

        return result;
    }

    static char[][] rotateRight(char[][] box) {
        int m = box.length;
        int n = box[0].length;
        char[][] result = new char[n][m];

        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                result[j][m - 1 - i] = box[i][j];
            }
        }

        return result;
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        int m = sc.nextInt();
        int n = sc.nextInt();

        char[][] box = new char[m][n];

        for (int i = 0; i < m; i++) {
            for (int j = 0; j < n; j++) {
                box[i][j] = sc.next().charAt(0);
            }
        }

        gravity(box);

        int k = sc.nextInt();

        for (int x = 0; x < k; x++) {
            String direction = sc.next();

            if (direction.equalsIgnoreCase("left")) {
                box = rotateLeft(box);
            } else if (direction.equalsIgnoreCase("right")) {
                box = rotateRight(box);
            }

            gravity(box);
        }

        for (char[] row : box) {
            System.out.println(new String(row));
        }

        sc.close();
    }
}