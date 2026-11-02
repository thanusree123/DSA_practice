class traversal{
    int data;
    traversal left;
    traversal right;
    traversal(int data){
        this.data=data;
        left=null;
        right=null;
    }
}
public class dfs_inorder_preorder_postorder {
    static void preorder(traversal root){
        if(root==null){
            return;
        }
        System.out.print(root.data+" ");
        preorder(root.left);
        preorder(root.right);
    }
    static void inorder(traversal root){
        if(root==null){
            return;
        }
        preorder(root.left);
        System.out.print(root.data+" ");
        preorder(root.right);
    }
    static void postorder(traversal root){
        if(root==null){
            return;
        }
        postorder(root.left);
        postorder(root.right);
        System.out.print(root.data+" ");
    }
    public static void main(String args[]){
        traversal root=new traversal(10);
        root.left=new traversal(20);
        root.right=new traversal(30);
        root.left.left=new traversal(40);
        root.left.right=new traversal(50);
        System.out.println("preorder");
        preorder(root);
        System.out.println("inorder");
        inorder(root);
        System.out.println("postorder");
        postorder(root);
    }
    
}
