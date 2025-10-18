#!/usr/bin/env python3
import pandas as pd
import os

print("=== Simple Performance Analysis ===")

# 检查结果文件
results_file = "results/performance_combined.csv"
print(f"Looking for: {os.path.abspath(results_file)}")

if os.path.exists(results_file):
    print("File found! Reading data...")
    df = pd.read_csv(results_file)
    print(f"Loaded {len(df)} records")
    print("\nData preview:")
    print(df.head())
    
    # 生成报告
    report_file = "results/performance_report.txt"
    with open(report_file, "w") as f:
        f.write("SORTING ALGORITHMS PERFORMANCE REPORT\n")
        f.write("=" * 60 + "\n\n")
        
        # 按数据规模分析
        sizes = sorted(df['DataSize'].unique())
        
        for size in sizes:
            f.write(f"DATA SIZE: {size:,} elements\n")
            f.write("-" * 50 + "\n")
            
            size_data = df[df['DataSize'] == size]
            
            for algo in sorted(df['Algorithm'].unique()):
                algo_data = size_data[size_data['Algorithm'] == algo]
                if not algo_data.empty:
                    avg_time = algo_data['ExecutionTime'].mean()
                    f.write(f"  {algo:25}: {avg_time:10.6f} seconds\n")
            f.write("\n")
        
        # 性能总结
        f.write("PERFORMANCE SUMMARY\n")
        f.write("-" * 50 + "\n")
        
        max_size = sizes[-1]
        max_data = df[df['DataSize'] == max_size]
        
        if not max_data.empty:
            fastest = max_data.loc[max_data['ExecutionTime'].idxmin()]
            f.write(f"Fastest algorithm for {max_size:,} elements:\n")
            f.write(f"  {fastest['Algorithm']}: {fastest['ExecutionTime']:.6f} seconds\n")
    
    print(f"Report generated: {report_file}")
    
    # 显示摘要
    print("\n=== KEY FINDINGS ===")
    print(f"Largest data size tested: {max_size:,} elements")
    print(f"Fastest algorithm: {fastest['Algorithm']} ({fastest['ExecutionTime']:.4f}s)")
    
else:
    print("Error: Results file not found")
    print("Current directory:", os.getcwd())
    print("Files in current directory:")
    for item in os.listdir("."):
        print(f"  {item}")
    if os.path.exists("results"):
        print("Files in results directory:")
        for item in os.listdir("results"):
            print(f"  results/{item}")
