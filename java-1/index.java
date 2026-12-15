// public class index {
//     public static void main(String[] args) {
//         int[] arr = {10,20,30,40,50};
//         System.out.println(arr[3]);
//     }
// }



// public class index {
//     public static void main(String[] args) {
//         int[] arr = {10,20,30,40,50};
//         for (int i = 0; i < arr.length; i++) {
//             System.out.println(arr[i]);
//         }
//     }
// }


// Array ke saare elements ka Sum Find karo

// public class index {
//     public static void main(String[] args) {
//         int sum = 0;
//         int[] arr = { 10, 20, 30, 40, 50 };
//         for (int i = 0; i < arr.length; i++) {
//             sum = sum + arr[i];
//         }
//         System.out.println(sum);
//     }


// Array ka Maximum Element Find karo

// public class index {
//     public static void main (String[] args) {
//         int[] arr = {10,20,30,40,50};
//         int max = arr[0];
//         for (int i = 1; i < arr.length; i++) {
//             if (arr[i] > max ) {
//                 max = arr[i];
//             }
//         }
//         System.out.println(max);
//     }
// }


public class index {
    public static void main (String[] args) {
        int[] arr = {10,30,40,60,45};
        int largest  =  Integer.MIN_VALUE;
        int SecondLargest = Integer.MIN_VALUE;

        for (int i = 0; i < arr.length; i++){
            if (arr[i] > largest) {
                SecondLargest = largest;
                largest = arr[i];
   
            } else if (arr[i] > SecondLargest && arr[i] != largest) {
                SecondLargest = arr[i];
            }
        }                           
        System.out.println(largest);
        System.out.println(SecondLargest);
    }   
}