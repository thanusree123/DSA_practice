import java.util.*;
class level{
    int data;
    level left;
    level right;
    level(int data){
        this.data=data;
        left=null;
        right=null;
    }
}
public class bfs_tree {
    static void bfs(level root){
        if(root==null){
            return;
        }
        Queue<level>q=new LinkedList<>();
        q.offer(root);
        while(!q.isEmpty()){
            level current=q.poll();
            System.out.print(current.data+" ");
            if(current.left!=null){
                q.offer(current.left);
            }
            if(current.right!=null){
                q.offer(current.right);
            }

        }

    }
    public static void main(String args[]){
        level root=new level(1);
        root.left=new level(2);
        root.right=new level(3);
        root.left.left=new level(4);
        root.left.right=new level(5);
        root.right.right=new level(6);
        System.out.println("bfs traversal");
        bfs(root);

    }
    
}
