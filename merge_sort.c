#include "sort_algorithms.h"

// 基础合并函数
void merge(int arr[], int low, int mid, int high) {
    int left_size = mid - low + 1;
    int right_size = high - mid;
    
    int* left = malloc(left_size * sizeof(int));
    int* right = malloc(right_size * sizeof(int));
    
    for (int i = 0; i < left_size; i++)
        left[i] = arr[low + i];
    for (int j = 0; j < right_size; j++)
        right[j] = arr[mid + 1 + j];
    
    int i = 0, j = 0, k = low;
    while (i < left_size && j < right_size) {
        if (left[i] <= right[j]) {
            arr[k] = left[i];
            i++;
        } else {
            arr[k] = right[j];
            j++;
        }
        k++;
    }
    
    while (i < left_size) {
        arr[k] = left[i];
        i++;
        k++;
    }
    
    while (j < right_size) {
        arr[k] = right[j];
        j++;
        k++;
    }
    
    free(left);
    free(right);
}

// 顺序归并排序
void merge_sort_sequential(int arr[], int low, int high) {
    if (low < high) {
        int mid = low + (high - low) / 2;
        merge_sort_sequential(arr, low, mid);
        merge_sort_sequential(arr, mid + 1, high);
        merge(arr, low, mid, high);
    }
}

// 并行归并排序
void merge_sort_parallel(int arr[], int low, int high) {
    // 设置并行阈值，避免过度并行化
    if (high - low > 1000) {
        int mid = low + (high - low) / 2;
        
        #pragma omp parallel sections num_threads(2)
        {
            #pragma omp section
            merge_sort_parallel(arr, low, mid);
            
            #pragma omp section
            merge_sort_parallel(arr, mid + 1, high);
        }
    } else {
        // 小数组使用顺序排序
        merge_sort_sequential(arr, low, high);
        return;
    }
    
    merge(arr, low, (low + high) / 2, high);
}
