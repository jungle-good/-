#!/usr/bin/env python3
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os
import sys

def analyze_performance():
    """分析性能测试结果 - 不依赖seaborn版本"""
    
    print("=== Analyzing Performance Results (No Seaborn) ===")
    
    # 检查结果文件
    results_file = "results/performance_combined.csv"
    if not os.path.exists(results_file):
        print(f"Error: Results file not found: {results_file}")
        return
    
    # 读取数据
    df = pd.read_csv(results_file)
    print(f"Loaded {len(df)} records")
    
    # 生成文本报告
    generate_text_report(df)
    
    # 创建简单图表
    create_simple_charts(df)

def generate_text_report(df):
    """生成详细的文本报告"""
    
    report_file = "results/performance_report.txt"
    
    with open(report_file, 'w') as f:
        f.write("SORTING ALGORITHMS PERFORMANCE REPORT\n")
        f.write("=" * 60 + "\n\n")
        
        # 按数据规模分析
        sizes = sorted(df['DataSize'].unique())
        
        for size in sizes:
            f.write(f"DATA SIZE: {size:,} elements\n")
            f.write("-" * 50 + "\n")
            
            size_data = df[df['DataSize'] == size]
            
            # 为每个优化级别显示结果
            for opt in ['O0', 'O1', 'O2', 'O3', 'Ofast']:
                opt_data = size_data[size_data['Optimization'] == opt]
                if not opt_data.empty:
                    f.write(f"\n{opt} Optimization:\n")
                    for algo in ['quick_recursive', 'quick_iterative', 'merge_sequential', 'merge_parallel']:
                        algo_data = opt_data[opt_data['Algorithm'] == algo]
                        if not algo_data.empty:
                            time = algo_data['ExecutionTime'].mean()
                            f.write(f"  {algo:20} : {time:10.6f} seconds\n")
            
            f.write("\n")
        
        # 性能提升总结
        f.write("PERFORMANCE IMPROVEMENT SUMMARY\n")
        f.write("-" * 50 + "\n")
        
        max_size = df['DataSize'].max()
        max_data = df[df['DataSize'] == max_size]
        
        for algo in df['Algorithm'].unique():
            o0_data = max_data[(max_data['Algorithm'] == algo) & (max_data['Optimization'] == 'O0')]
            ofast_data = max_data[(max_data['Algorithm'] == algo) & (max_data['Optimization'] == 'Ofast')]
            
            if not o0_data.empty and not ofast_data.empty:
                o0_time = o0_data['ExecutionTime'].mean()
                ofast_time = ofast_data['ExecutionTime'].mean()
                improvement = (o0_time / ofast_time - 1) * 100
                speedup = o0_time / ofast_time
                f.write(f"{algo:25} : {improvement:6.1f}% improvement ({speedup:.2f}x speedup)\n")
        
        # 最佳算法识别
        f.write("\nBEST PERFORMING ALGORITHMS\n")
        f.write("-" * 50 + "\n")
        
        for size in sizes[-3:]:  # 只看最大的三个规模
            size_data = df[df['DataSize'] == size]
            if not size_data.empty:
                fastest = size_data.loc[size_data['ExecutionTime'].idxmin()]
                f.write(f"Size {size:8,} : {fastest['Algorithm']:20} with {fastest['Optimization']:4} ({fastest['ExecutionTime']:.6f}s)\n")
    
    print(f"Report generated: {report_file}")

def create_simple_charts(df):
    """创建简单的图表"""
    
    os.makedirs('results/charts', exist_ok=True)
    
    # 图表1: 主要性能对比
    plt.figure(figsize=(12, 8))
    
    # 使用最大的数据规模
    max_size = df['DataSize'].max()
    plot_data = df[df['DataSize'] == max_size]
    
    if not plot_data.empty:
        # 分组数据
        algorithms = ['quick_recursive', 'quick_iterative', 'merge_sequential', 'merge_parallel']
        optimizations = ['O0', 'O1', 'O2', 'O3', 'Ofast']
        
        x = np.arange(len(optimizations))
        width = 0.2
        
        for i, algo in enumerate(algorithms):
            times = []
            for opt in optimizations:
                algo_opt_data = plot_data[(plot_data['Algorithm'] == algo) & (plot_data['Optimization'] == opt)]
                if not algo_opt_data.empty:
                    times.append(algo_opt_data['ExecutionTime'].mean())
                else:
                    times.append(0)
            
            plt.bar(x + (i-2)*width, times, width, label=algo, alpha=0.8)
        
        plt.xlabel('Optimization Level')
        plt.ylabel('Execution Time (seconds)')
        plt.title(f'Sorting Performance Comparison ({max_size:,} elements)')
        plt.xticks(x, optimizations)
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig('results/charts/performance_comparison.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("Created: results/charts/performance_comparison.png")
    
    # 图表2: 可扩展性分析
    plt.figure(figsize=(10, 6))
    
    ofast_data = df[df['Optimization'] == 'Ofast']
    if not ofast_data.empty:
        for algo in ['quick_recursive', 'merge_parallel']:
            algo_data = ofast_data[ofast_data['Algorithm'] == algo]
            if not algo_data.empty:
                sizes = sorted(algo_data['DataSize'].unique())
                times = [algo_data[algo_data['DataSize'] == s]['ExecutionTime'].mean() for s in sizes]
                plt.plot(sizes, times, 'o-', label=algo, linewidth=2, markersize=6)
        
        plt.xlabel('Data Size')
        plt.ylabel('Execution Time (seconds)')
        plt.title('Algorithm Scalability (Ofast Optimization)')
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig('results/charts/scalability.png', dpi=300, bbox_inches='tight')
        plt.close()
        print("Created: results/charts/scalability.png")

if __name__ == "__main__":
    # 检查必要包
    try:
        import pandas as pd
        import matplotlib.pyplot as plt
        import numpy as np
    except ImportError as e:
        print(f"Error: Missing required package: {e}")
        sys.exit(1)
    
    analyze_performance()
