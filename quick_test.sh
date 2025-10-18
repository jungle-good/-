#!/bin/bash

echo "=== Quick Test Mode ==="

# 编译调试版本
echo "Compiling debug version..."
gcc -O0 -g -fopenmp -Isrc \
    src/quick_sort.c \
    src/merge_sort.c \
    src/test_utils.c \
    src/main.c \
    -o sort_test_debug

if [ $? -ne 0 ]; then
    echo "Compilation failed!"
    exit 1
fi

echo "Running correctness tests..."
./sort_test_debug --correctness-only

echo ""
echo "Quick test completed!"
echo "For full performance tests, run: make full-test"
