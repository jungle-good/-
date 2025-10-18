#include "sort_algorithms.h"

// 生成测试数据
void generate_test_data(const char* filename, int size, int data_type) {
    FILE* file = fopen(filename, "w");
    if (!file) {
        printf("Error opening file for writing: %s\n", filename);
        return;
    }
    
    srand(time(NULL));
    fprintf(file, "%d\n", size);
    
    switch(data_type) {
        case 0: // 随机数据
            for (int i = 0; i < size; i++) {
                fprintf(file, "%d\n", rand() % (size * 10));
            }
            break;
            
        case 1: // 部分有序数据
            for (int i = 0; i < size; i++) {
                if (i % 100 == 0 && i > 0) {
                    fprintf(file, "%d\n", rand() % (size * 10));
                } else {
                    fprintf(file, "%d\n", i);
                }
            }
            break;
            
        case 2: // 逆序数据
            for (int i = size - 1; i >= 0; i--) {
                fprintf(file, "%d\n", i);
            }
            break;
            
        case 3: // 大量重复数据
            for (int i = 0; i < size; i++) {
                fprintf(file, "%d\n", rand() % 100);
            }
            break;
    }
    
    fclose(file);
    printf("Generated test data: %s with %d elements (type: %d)\n", filename, size, data_type);
}

// 读取测试数据
void read_test_data(const char* filename, int arr[], int* size) {
    FILE* file = fopen(filename, "r");
    if (!file) {
        printf("Error opening file for reading: %s\n", filename);
        return;
    }
    
    fscanf(file, "%d", size);
    
    for (int i = 0; i < *size; i++) {
        fscanf(file, "%d", &arr[i]);
    }
    
    fclose(file);
}

// 检查数组是否已排序
int is_sorted(int arr[], int size) {
    for (int i = 1; i < size; i++) {
        if (arr[i] < arr[i - 1]) {
            return 0;
        }
    }
    return 1;
}

// 复制数组
void copy_array(int dest[], int src[], int size) {
    memcpy(dest, src, size * sizeof(int));
}

// 打印数组（用于调试）
void print_array(int arr[], int size) {
    printf("[");
    for (int i = 0; i < (size < 10 ? size : 10); i++) {
        printf("%d", arr[i]);
        if (i < size - 1 && i < 9) printf(", ");
    }
    if (size > 10) printf(", ...");
    printf("]\n");
}

// 测试算法正确性
void test_algorithm_correctness() {
    printf("=== Testing Algorithm Correctness ===\n");
    
    int test_data[] = {64, 34, 25, 12, 22, 11, 90, 5};
    int size = sizeof(test_data) / sizeof(test_data[0]);
    int* test_arr = malloc(size * sizeof(int));
    
    // 测试快速排序（递归）
    copy_array(test_arr, test_data, size);
    printf("Original: ");
    print_array(test_arr, size);
    
    quick_sort_recursive(test_arr, 0, size - 1);
    printf("Quick Sort (Recursive): ");
    print_array(test_arr, size);
    printf("Sorted: %s\n\n", is_sorted(test_arr, size) ? "Yes" : "No");
    
    // 测试快速排序（非递归）
    copy_array(test_arr, test_data, size);
    quick_sort_iterative(test_arr, 0, size - 1);
    printf("Quick Sort (Iterative): ");
    print_array(test_arr, size);
    printf("Sorted: %s\n\n", is_sorted(test_arr, size) ? "Yes" : "No");
    
    // 测试归并排序（顺序）
    copy_array(test_arr, test_data, size);
    merge_sort_sequential(test_arr, 0, size - 1);
    printf("Merge Sort (Sequential): ");
    print_array(test_arr, size);
    printf("Sorted: %s\n\n", is_sorted(test_arr, size) ? "Yes" : "No");
    
    // 测试归并排序（并行）
    copy_array(test_arr, test_data, size);
    merge_sort_parallel(test_arr, 0, size - 1);
    printf("Merge Sort (Parallel): ");
    print_array(test_arr, size);
    printf("Sorted: %s\n\n", is_sorted(test_arr, size) ? "Yes" : "No");
    
    free(test_arr);
    printf("=== Correctness Tests Completed ===\n\n");
}
