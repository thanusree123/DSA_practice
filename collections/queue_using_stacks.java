import java.util.*;
class MyStack
{
    Stack<Integer>st1=new Stack<>();
    Stack<Integer>st2=new Stack<>();
    public void push(int val){
        st1.push(val);
    }
    public int pop(){
        if(st2.isEmpty()){
        while(!st1.isEmpty()){
            st2.push(st1.pop());

        }
    }
    return st2.pop();
}
public int peek(){
    if(st2.isEmpty()){
        while(!st1.isEmpty()){
            st2.push(st1.pop());

        }
    }
    return st2.pop();

}
public boolean empty(){
    return st1.isEmpty()&& st2.isEmpty();
}
}
public class queue_using_stacks {
    public static void main(String args[]){
        Scanner s=new Scanner(System.in);
        MyStack sta=new MyStack();
        int n=s.nextInt();
        for (int i=0;i<n;i++){
            String choice=s.next();
            switch(choice){
                case "push":
                    int val=s.nextInt();
                    sta.push(val);
                    break;
                case "pop":
                    if(!sta.empty()){
                        System.out.print(sta.pop());
                    }
                    break;
                    case "peek":
                        if(!sta.empty()){
                            System.out.print(sta.peek());
                        }
                        break;
                        case "empty":
                            System.out.println(sta.empty());
                            break;

            }

        }
        s.close();
    }
    
}
