#!/bin/bash

echo "=== Simple Performance Test ==="

# 检查是否有可执行文件
if [ ! -f "sort_test_O2" ]; then
    echo "Error: No executable found. Please compile first."
    exit 1
fi

# 创建必要的目录
mkdir -p results
mkdir -p data

# 清空之前的性能数据
> results/performance_data.csv

# 找到可用的可执行文件
EXECUTABLES=$(ls sort_test_* 2>/dev/null)

if [ -z "$EXECUTABLES" ]; then
    echo "Error: No sort_test executables found"
    exit 1
fi

echo "Found executables: $EXECUTABLES"

# 测试数据规模（从小开始）
SIZES=(1000 5000 10000)

# 为每个可执行文件运行测试
for EXEC in $EXECUTABLES; do
    echo ""
    echo "========================================="
    echo "Testing with: $EXEC"
    echo "========================================="
    
    # 从文件名提取优化级别
    OPT=$(echo $EXEC | sed 's/sort_test_//')
    
    for SIZE in "${SIZES[@]}"; do
        echo "Testing with $SIZE elements..."
        
        # 运行测试（超时保护）
        timeout 30s ./$EXEC --correctness-only 2>/dev/null
        
        # 检查是否有性能数据生成
        if [ -f "results/performance_data.csv" ]; then
            # 为每行添加优化级别信息
            if [ -s "results/performance_data.csv" ]; then
                tail -n +2 "results/performance_data.csv" | while IFS=, read -r algo size time sorted; do
                    echo "$OPT,$algo,$size,$time,$sorted" >> results/performance_simple.csv
                done
            fi
            # 清空文件准备下一次运行
            > results/performance_data.csv
        fi
    done
done

# 创建合并的CSV文件头
echo "Optimization,Algorithm,DataSize,ExecutionTime,IsSorted" > results/performance_combined.csv
if [ -f "results/performance_simple.csv" ]; then
    cat results/performance_simple.csv >> results/performance_combined.csv
    echo "Results saved to: results/performance_combined.csv"
    echo "Sample of results:"
    head -10 results/performance_combined.csv
else
    echo "Warning: No performance data collected"
fi

echo ""
echo "=== Simple Test Completed ==="
