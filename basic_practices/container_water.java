package basic_practices;
public class container_water {
    public static void main(String args[]){
        int arr[]={1, 8, 6, 2, 5, 4, 8, 3, 7};
        int n=arr.length;
        int max=0;
        int left=0;
        int right=n-1;
        while(left<=right){
            int water=Math.min(arr[left],arr[right])*(right-left);
            max=Math.max(max,water);
            if(arr[left]<arr[right]){
                left++;
                right--;
                while(left<right && arr[left]<=arr[left+1]){
                    left++;
                }
                while(left<right && arr[right]<=arr[right-1]){
                    right--;
                }
            }
            else{
                right--;
                left++;
                while(left<right && arr[left]<=arr[left+1]){
                    left++;
                }
                while(left<right && arr[right]<=arr[right-1]){
                    right--;
                }
            }
        }
        System.out.println(max);
    }
    
}
