#ifndef SORT_ALGORITHMS_H
#define SORT_ALGORITHMS_H

#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <omp.h>

// 通用交换函数
#define SWAP(a, b) do { \
    __typeof__(a) temp = a; \
    a = b; \
    b = temp; \
} while(0)

// 插入排序（用于小数组优化）
void insertion_sort(int arr[], int n);

// 快速排序函数声明
void quick_sort_recursive(int arr[], int low, int high);
void quick_sort_iterative(int arr[], int low, int high);
int partition(int arr[], int low, int high);
int median_of_three(int arr[], int low, int high);

// 归并排序函数声明
void merge_sort_sequential(int arr[], int low, int high);
void merge_sort_parallel(int arr[], int low, int high);
void merge(int arr[], int low, int mid, int high);

// 测试工具函数
void generate_test_data(const char* filename, int size, int data_type);
void read_test_data(const char* filename, int arr[], int* size);
int is_sorted(int arr[], int size);
void copy_array(int dest[], int src[], int size);
void test_algorithm_correctness();

// 性能测试函数
void performance_test(const char* algorithm_name, int arr[], int size, int* original_arr);
void run_comprehensive_tests();

#endif
