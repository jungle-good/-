#!/bin/bash

echo "=== Running Performance Tests for All Optimization Levels ==="

# 检查是否已编译
if [ ! -f "../sort_test_O0" ]; then
    echo "Error: Executables not found. Please run compile_all.sh first."
    exit 1
fi

# 创建结果目录
mkdir -p ../results
mkdir -p ../data

# 清空之前的性能数据
> ../results/performance_data.csv

# 定义优化级别
OPT_LEVELS=("O0" "O1" "O2" "O3" "Ofast")

# 为每个优化级别运行测试
for OPT in "${OPT_LEVELS[@]}"; do
    echo ""
    echo "========================================="
    echo "Testing with -$OPT optimization"
    echo "========================================="
    
    # 设置环境变量用于OpenMP
    export OMP_NUM_THREADS=4
    
    # 运行测试并记录时间
    start_time=$(date +%s)
    ../sort_test_$OPT
    end_time=$(date +%s)
    
    execution_time=$((end_time - start_time))
    echo "Total execution time: ${execution_time} seconds"
    
    # 重命名结果文件以包含优化级别
    if [ -f "../results/performance_data.csv" ]; then
        cp "../results/performance_data.csv" "../results/performance_data_${OPT}.csv"
        echo "Results saved to: results/performance_data_${OPT}.csv"
    fi
done

echo ""
echo "=== Performance Tests Completed ==="
echo "Individual result files:"
for OPT in "${OPT_LEVELS[@]}"; do
    if [ -f "../results/performance_data_${OPT}.csv" ]; then
        echo "  results/performance_data_${OPT}.csv"
    fi
done

# 合并所有结果
echo "Merging all results..."
echo "Algorithm,Optimization,DataSize,ExecutionTime,IsSorted" > ../results/performance_combined.csv
for OPT in "${OPT_LEVELS[@]}"; do
    if [ -f "../results/performance_data_${OPT}.csv" ]; then
        # 跳过第一行标题，为每行添加优化级别
        tail -n +2 "../results/performance_data_${OPT}.csv" | sed "s/^/$OPT,/" >> ../results/performance_combined.csv
    fi
done

echo "Combined results: results/performance_combined.csv"
