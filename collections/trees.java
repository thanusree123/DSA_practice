
class Tree{
    int data;
    Tree left;
    Tree right;
    Tree(int data){
        this.data=data;
        left=null;
        right=null;

    }
}
public class trees {
    public static void main(String args[]){
        Tree root=new Tree(1);
        root.left=new Tree(2);
        root.right=new Tree(3);
        root.left.left=new Tree(4);
        root.left.right=new Tree(5);
        System.out.print(root.data);
        System.out.print(root.left.data);
        System.out.print(root.right.data);
        System.out.print(root.left.left.data);
        System.out.print(root.left.right.data);

    }
    
}
