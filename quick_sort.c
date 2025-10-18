#include "sort_algorithms.h"

// 插入排序优化
void insertion_sort(int arr[], int n) {
    for (int i = 1; i < n; i++) {
        int key = arr[i];
        int j = i - 1;
        
        while (j >= 0 && arr[j] > key) {
            arr[j + 1] = arr[j];
            j--;
        }
        arr[j + 1] = key;
    }
}

// 三数取中法选择pivot
int median_of_three(int arr[], int low, int high) {
    int mid = low + (high - low) / 2;
    
    // 对三个元素进行排序
    if (arr[low] > arr[mid])
        SWAP(arr[low], arr[mid]);
    if (arr[low] > arr[high])
        SWAP(arr[low], arr[high]);
    if (arr[mid] > arr[high])
        SWAP(arr[mid], arr[high]);
    
    return mid;
}

// 分区函数
int partition(int arr[], int low, int high) {
    // 使用三数取中法选择pivot
    int pivot_idx = median_of_three(arr, low, high);
    SWAP(arr[pivot_idx], arr[high]);
    
    int pivot = arr[high];
    int i = low - 1;
    
    for (int j = low; j < high; j++) {
        if (arr[j] <= pivot) {
            i++;
            SWAP(arr[i], arr[j]);
        }
    }
    SWAP(arr[i + 1], arr[high]);
    return i + 1;
}

// 递归版本快速排序（带小数组优化）
void quick_sort_recursive(int arr[], int low, int high) {
    // 小数组使用插入排序优化
    if (high - low < 50) {
        insertion_sort(arr + low, high - low + 1);
        return;
    }
    
    if (low < high) {
        int pi = partition(arr, low, high);
        quick_sort_recursive(arr, low, pi - 1);
        quick_sort_recursive(arr, pi + 1, high);
    }
}

// 非递归版本快速排序
void quick_sort_iterative(int arr[], int low, int high) {
    // 使用栈模拟递归
    int stack[high - low + 1];
    int top = -1;
    
    stack[++top] = low;
    stack[++top] = high;
    
    while (top >= 0) {
        high = stack[top--];
        low = stack[top--];
        
        int pi = partition(arr, low, high);
        
        // 优先处理较小的子数组，减少栈深度
        if (pi - low < high - pi) {
            if (pi + 1 < high) {
                stack[++top] = pi + 1;
                stack[++top] = high;
            }
            if (pi - 1 > low) {
                stack[++top] = low;
                stack[++top] = pi - 1;
            }
        } else {
            if (pi - 1 > low) {
                stack[++top] = low;
                stack[++top] = pi - 1;
            }
            if (pi + 1 < high) {
                stack[++top] = pi + 1;
                stack[++top] = high;
            }
        }
    }
}
