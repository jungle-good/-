#!/bin/bash

echo "=== Compiling Sorting Algorithms with Different Optimization Levels ==="

# 创建结果目录
mkdir -p results
mkdir -p data

# 定义优化级别
OPT_LEVELS=("O0" "O1" "O2" "O3" "Ofast")

# 编译每个优化级别
for OPT in "${OPT_LEVELS[@]}"; do
    echo "Compiling with -$OPT..."
    
    gcc -$OPT -fopenmp -Isrc \
        src/quick_sort.c \
        src/merge_sort.c \
        src/test_utils.c \
        src/main.c \
        -o sort_test_$OPT
    
    if [ $? -eq 0 ]; then
        echo "Success: sort_test_$OPT created"
    else
        echo "Error: Failed to compile with -$OPT"
        # 尝试不使用OpenMP编译
        echo "Trying without OpenMP..."
        gcc -$OPT -Isrc \
            src/quick_sort.c \
            src/merge_sort.c \
            src/test_utils.c \
            src/main.c \
            -o sort_test_$OPT
        if [ $? -eq 0 ]; then
            echo "Success: sort_test_$OPT created (without OpenMP)"
        else
            echo "Failed to compile even without OpenMP"
        fi
    fi
done

echo ""
echo "=== Compilation Summary ==="
for OPT in "${OPT_LEVELS[@]}"; do
    if [ -f "sort_test_$OPT" ]; then
        echo "  ✓ sort_test_$OPT"
    else
        echo "  ✗ sort_test_$OPT (failed)"
    fi
done
