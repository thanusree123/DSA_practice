
import java.util.*;

class MinStack {

    Stack<Integer> st = new Stack<>();
    Stack<Integer> minSt = new Stack<>();

    public void push(int val) {

        st.push(val);

        if (minSt.isEmpty() || val <= minSt.peek()) {
            minSt.push(val);
        }
    }

    public void pop() {

        if (st.isEmpty()) {
            System.out.println("Stack is empty");
            return;
        }

        int removed = st.pop();

        if (removed == minSt.peek()) {
            minSt.pop();
        }
    }

    public int top() {

        if (st.isEmpty()) {
            return -1;
        }

        return st.peek();
    }

    public int getMin() {

        if (minSt.isEmpty()) {
            return -1;
        }

        return minSt.peek();
    }
}

public class min_stack {

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        MinStack stack = new MinStack();

        int n = sc.nextInt();

        for (int i = 0; i < n; i++) {

            String operation = sc.next();

            switch (operation) {

                case "push":
                    int value = sc.nextInt();
                    stack.push(value);
                    break;

                case "pop":
                    stack.pop();
                    break;

                case "top":
                    System.out.println(stack.top());
                    break;

                case "getMin":
                    System.out.println(stack.getMin());
                    break;

                default:
                    System.out.println("Invalid operation");
            }
        }

        sc.close();
    }
}
