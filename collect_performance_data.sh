#!/bin/bash

echo "=== Collecting Performance Data for All Optimization Levels ==="

# 进入项目根目录
cd "$(dirname "$0")/.." || exit 1

# 创建必要的目录
mkdir -p results/charts data

# 清空之前的性能数据
> results/raw_performance_data.csv
echo "Timestamp,Optimization,Algorithm,DataSize,ExecutionTime,IsSorted,MemoryUsage" > results/raw_performance_data.csv

# 定义测试参数
OPT_LEVELS=("O0" "O1" "O2" "O3" "Ofast")
DATA_SIZES=(1000 5000 10000 50000 100000)
ALGORITHMS=("quick_recursive" "quick_iterative" "merge_sequential" "merge_parallel")

# 编译所有优化版本
echo "=== Compiling All Optimization Levels ==="
for OPT in "${OPT_LEVELS[@]}"; do
    echo "Compiling with -$OPT..."
    gcc -$OPT -fopenmp -Isrc \
        src/quick_sort.c \
        src/merge_sort.c \
        src/test_utils.c \
        src/main.c \
        -o sort_test_$OPT 2>/dev/null
    
    if [ $? -eq 0 ]; then
        echo "  ✓ sort_test_$OPT"
    else
        # 尝试不使用OpenMP
        gcc -$OPT -Isrc \
            src/quick_sort.c \
            src/merge_sort.c \
            src/test_utils.c \
            src/main.c \
            -o sort_test_$OPT 2>/dev/null && echo "  ✓ sort_test_$OPT (no OpenMP)" || echo "  ✗ sort_test_$OPT"
    fi
done

# 运行性能测试
echo ""
echo "=== Running Performance Tests ==="

for OPT in "${OPT_LEVELS[@]}"; do
    if [ ! -f "sort_test_$OPT" ]; then
        echo "Skipping $OPT - executable not found"
        continue
    fi
    
    echo "Testing optimization level: $OPT"
    
    for SIZE in "${DATA_SIZES[@]}"; do
        # 生成测试数据（如果不存在）
        DATA_FILE="data/random_${SIZE}.txt"
        if [ ! -f "$DATA_FILE" ]; then
            echo "  Generating test data: $SIZE elements"
            ./sort_test_$OPT --generate-only $SIZE 2>/dev/null || \
            ./manual_data_generator $SIZE 2>/dev/null
        fi
        
        # 运行性能测试
        echo "    Testing size: $SIZE"
        ./sort_test_$OPT --size $SIZE 2>/dev/null
        
        # 收集结果（如果程序输出了结果）
        if [ -f "results/performance_data.csv" ]; then
            TIMESTAMP=$(date +"%Y-%m-%d %H:%M:%S")
            while IFS=, read -r algorithm size time sorted; do
                if [ "$algorithm" != "Algorithm" ]; then
                    echo "$TIMESTAMP,$OPT,$algorithm,$size,$time,$sorted,0" >> results/raw_performance_data.csv
                fi
            done < results/performance_data.csv
            rm results/performance_data.csv
        fi
    done
done

# 处理收集的数据
echo ""
echo "=== Processing Collected Data ==="
python3 scripts/process_performance_data.py

echo "=== Data Collection Completed ==="
echo "Raw data: results/raw_performance_data.csv"
echo "Processed data: results/performance_analysis.csv"
