#include "sort_algorithms.h"
#include <string.h>

// 性能测试函数
void performance_test(const char* algorithm_name, int arr[], int size, int* original_arr) {
    int* test_arr = malloc(size * sizeof(int));
    double start_time, end_time;
    
    copy_array(test_arr, original_arr, size);
    
    start_time = omp_get_wtime();
    
    if (strcmp(algorithm_name, "quick_recursive") == 0) {
        quick_sort_recursive(test_arr, 0, size - 1);
    } else if (strcmp(algorithm_name, "quick_iterative") == 0) {
        quick_sort_iterative(test_arr, 0, size - 1);
    } else if (strcmp(algorithm_name, "merge_sequential") == 0) {
        merge_sort_sequential(test_arr, 0, size - 1);
    } else if (strcmp(algorithm_name, "merge_parallel") == 0) {
        merge_sort_parallel(test_arr, 0, size - 1);
    }
    
    end_time = omp_get_wtime();
    
    double execution_time = end_time - start_time;
    int sorted = is_sorted(test_arr, size);
    
    // 输出结果到控制台
    printf("  %-25s: %8.6f seconds, Sorted: %s\n", 
           algorithm_name, execution_time, sorted ? "Yes" : "No");
    
    // 保存结果到CSV文件
    FILE* csv_file = fopen("results/performance_data.csv", "a");
    if (csv_file) {
        fprintf(csv_file, "%s,%d,%.6f,%s\n", 
                algorithm_name, size, execution_time, sorted ? "Yes" : "No");
        fclose(csv_file);
    }
    
    free(test_arr);
}

// 运行单个数据规模的测试
void run_single_test(int size, int data_type) {
    char filename[100];
    const char* data_types[] = {"random", "partially_sorted", "reverse", "many_duplicates"};
    
    sprintf(filename, "data/test_data_%s_%d.txt", data_types[data_type], size);
    
    // 生成测试数据（如果不存在）
    FILE* test_file = fopen(filename, "r");
    if (!test_file) {
        printf("Generating test data: %s\n", filename);
        generate_test_data(filename, size, data_type);
    } else {
        fclose(test_file);
    }
    
    // 读取测试数据
    int* original_arr = malloc(size * sizeof(int));
    int actual_size;
    read_test_data(filename, original_arr, &actual_size);
    
    if (actual_size != size) {
        printf("Warning: Expected size %d, got %d\n", size, actual_size);
        size = actual_size;
    }
    
    printf("Testing with %d elements (%s):\n", size, data_types[data_type]);
    
    // 测试所有算法
    performance_test("quick_recursive", original_arr, size, original_arr);
    performance_test("quick_iterative", original_arr, size, original_arr);
    performance_test("merge_sequential", original_arr, size, original_arr);
    performance_test("merge_parallel", original_arr, size, original_arr);
    
    printf("\n");
    free(original_arr);
}

// 运行综合测试
void run_comprehensive_tests() {
    printf("=== Starting Comprehensive Performance Tests ===\n\n");
    
    // 初始化CSV文件
    FILE* csv_file = fopen("results/performance_data.csv", "w");
    if (csv_file) {
        fprintf(csv_file, "Algorithm,DataSize,ExecutionTime,IsSorted\n");
        fclose(csv_file);
    }
    
    // 确保目录存在
    system("mkdir -p data results");
    
    // 测试不同数据规模 - 从小的开始
    int sizes[] = {1000, 5000, 10000, 50000};
    int num_sizes = sizeof(sizes) / sizeof(sizes[0]);
    
    // 只测试随机数据以简化
    printf("Testing with random data:\n");
    for (int i = 0; i < num_sizes; i++) {
        run_single_test(sizes[i], 0);  // 0 = random data
    }
    
    printf("=== Performance Tests Completed ===\n");
    printf("Results saved to: results/performance_data.csv\n");
}

int main(int argc, char* argv[]) {
    printf("=========================================\n");
    printf("    Sorting Algorithms Performance Test\n");
    printf("=========================================\n\n");
    
    // 设置随机种子
    srand(time(NULL));
    
    // 测试算法正确性
    test_algorithm_correctness();
    
    // 总是运行性能测试（移除 --correctness-only 检查）
    printf("Proceeding with performance tests...\n");
    run_comprehensive_tests();
    
    return 0;
}
