
import java.util.*;

public class baseball_game {

    public static void main(String[] args) {

        Scanner s = new Scanner(System.in);

        Stack<Integer> st = new Stack<>();

        int n = s.nextInt();

        for (int i = 0; i < n; i++) {

            String op = s.next();

            if (op.equals("C")) {

                st.pop();

            }

            else if (op.equals("D")) {

                int prev = st.peek();

                st.push(prev * 2);

            }

            else if (op.equals("+")) {

                int first = st.pop();

                int second = st.peek();

                st.push(first);

                st.push(first + second);

            }

            else {

                int score = Integer.parseInt(op);

                st.push(score);

            }
        }

        int total = 0;

        while (!st.isEmpty()) {

            total = total + st.pop();

        }

        System.out.println("Total Score: " + total);

        s.close();
    }
}
