#!/usr/bin/env python3
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os
import seaborn as sns

def analyze_performance():
    """分析性能测试结果"""
    
    print("=== Analyzing Performance Results ===")
    
    # 检查结果文件
    results_file = "../results/performance_combined.csv"
    if not os.path.exists(results_file):
        print(f"Error: Results file not found: {results_file}")
        return
    
    # 读取数据
    df = pd.read_csv(results_file)
    print(f"Loaded {len(df)} records")
    print("\nData sample:")
    print(df.head())
    
    # 基本统计
    print("\n=== Basic Statistics ===")
    print(df.groupby(['Algorithm', 'Optimization'])['ExecutionTime'].describe())
    
    # 设置图表样式
    plt.style.use('default')
    sns.set_palette("husl")
    
    # 创建图表
    create_performance_charts(df)
    create_comparison_charts(df)
    create_scalability_analysis(df)
    
    print("\nAnalysis completed. Charts saved to results/charts/")

def create_performance_charts(df):
    """创建性能对比图表"""
    
    # 筛选100,000个元素的数据进行主要分析
    df_100k = df[df['DataSize'] == 100000]
    
    # 图表1: 不同优化级别的性能对比
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))
    
    # 1.1 优化级别对比（条形图）
    pivot_data = df_100k.pivot_table(index='Optimization', columns='Algorithm', 
                                   values='ExecutionTime', aggfunc='mean')
    
    pivot_data.plot(kind='bar', ax=ax1, alpha=0.8)
    ax1.set_title('Performance by Optimization Level\n(100,000 Random Elements)', 
                  fontsize=14, fontweight='bold')
    ax1.set_ylabel('Execution Time (seconds)')
    ax1.legend(title='Algorithm')
    ax1.grid(True, alpha=0.3)
    
    # 1.2 数据分布对比
    df_random = df[df['DataSize'] == 100000]
    algo_performance = df_random.groupby(['Algorithm', 'Optimization'])['ExecutionTime'].mean().unstack()
    
    optimizations = ['O0', 'O1', 'O2', 'O3', 'Ofast']
    x = np.arange(len(optimizations))
    width = 0.2
    
    for i, algo in enumerate(['quick_recursive', 'quick_iterative', 'merge_sequential', 'merge_parallel']):
        times = [algo_performance.loc[algo, opt] for opt in optimizations]
        ax2.bar(x + (i-1.5)*width, times, width, label=algo, alpha=0.8)
    
    ax2.set_xlabel('Optimization Level')
    ax2.set_ylabel('Execution Time (seconds)')
    ax2.set_title('Algorithm Performance Across Optimization Levels', 
                  fontsize=14, fontweight='bold')
    ax2.set_xticks(x)
    ax2.set_xticklabels(optimizations)
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    # 1.3 性能提升比例
    o0_times = df_100k[df_100k['Optimization'] == 'O0'].groupby('Algorithm')['ExecutionTime'].mean()
    ofast_times = df_100k[df_100k['Optimization'] == 'Ofast'].groupby('Algorithm')['ExecutionTime'].mean()
    speedup = (o0_times / ofast_times).sort_values(ascending=False)
    
    speedup.plot(kind='bar', ax=ax3, color='lightgreen', alpha=0.8)
    ax3.set_title('Performance Improvement (O0 → Ofast)\nSpeedup Ratio', 
                  fontsize=14, fontweight='bold')
    ax3.set_ylabel('Speedup Ratio (O0 time / Ofast time)')
    ax3.grid(True, alpha=0.3)
    
    # 添加数值标签
    for i, v in enumerate(speedup):
        ax3.text(i, v + 0.1, f'{v:.1f}x', ha='center', va='bottom', fontweight='bold')
    
    # 1.4 并行化收益
    sequential_times = df_100k[df_100k['Algorithm'] == 'merge_sequential'].groupby('Optimization')['ExecutionTime'].mean()
    parallel_times = df_100k[df_100k['Algorithm'] == 'merge_parallel'].groupby('Optimization')['ExecutionTime'].mean()
    parallel_speedup = sequential_times / parallel_times
    
    ax4.plot(optimizations, parallel_speedup, 'o-', linewidth=2, markersize=8, 
             color='red', label='Parallel Speedup')
    ax4.axhline(y=1, color='gray', linestyle='--', alpha=0.7, label='Baseline')
    ax4.set_xlabel('Optimization Level')
    ax4.set_ylabel('Speedup Ratio (Sequential/Parallel)')
    ax4.set_title('Parallel Merge Sort Speedup', fontsize=14, fontweight='bold')
    ax4.legend()
    ax4.grid(True, alpha=0.3)
    
    # 添加数值标签
    for i, (opt, speedup_val) in enumerate(zip(optimizations, parallel_speedup)):
        ax4.annotate(f'{speedup_val:.1f}x', (i, speedup_val), 
                    textcoords="offset points", xytext=(0,10), ha='center', fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('../results/charts/performance_comparison.png', dpi=300, bbox_inches='tight')
    plt.close()

def create_comparison_charts(df):
    """创建算法对比图表"""
    
    # 使用O3优化的数据进行对比
    df_o3 = df[df['Optimization'] == 'O3']
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
    
    # 2.1 不同数据规模的性能
    sizes = sorted(df_o3['DataSize'].unique())
    algorithms = ['quick_recursive', 'quick_iterative', 'merge_sequential', 'merge_parallel']
    colors = ['blue', 'orange', 'green', 'red']
    
    for algo, color in zip(algorithms, colors):
        algo_data = df_o3[df_o3['Algorithm'] == algo]
        times = algo_data.groupby('DataSize')['ExecutionTime'].mean()
        ax1.plot(sizes, times, 'o-', label=algo, color=color, linewidth=2, markersize=6)
    
    ax1.set_xlabel('Data Size')
    ax1.set_ylabel('Execution Time (seconds)')
    ax1.set_title('Algorithm Scalability (O3 Optimization)', fontsize=14, fontweight='bold')
    ax1.set_xscale('log')
    ax1.set_yscale('log')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # 2.2 最佳算法对比（Ofast优化）
    df_ofast = df[df['Optimization'] == 'Ofast']
    best_times = df_ofast.groupby(['Algorithm', 'DataSize'])['ExecutionTime'].mean().unstack()
    
    best_times.T.plot(kind='line', ax=ax2, marker='o', linewidth=2, markersize=6)
    ax2.set_xlabel('Data Size')
    ax2.set_ylabel('Execution Time (seconds)')
    ax2.set_title('Best Performance Comparison (Ofast Optimization)', 
                  fontsize=14, fontweight='bold')
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('../results/charts/algorithm_comparison.png', dpi=300, bbox_inches='tight')
    plt.close()

def create_scalability_analysis(df):
    """创建可扩展性分析"""
    
    # 分析不同数据规模下的性能
    fig, ax = plt.subplots(figsize=(12, 8))
    
    # 使用Ofast优化的数据
    df_ofast = df[df['Optimization'] == 'Ofast']
    
    sizes = sorted(df_ofast['DataSize'].unique())
    algorithms = ['quick_recursive', 'merge_parallel']  # 对比最佳版本
    
    for algo in algorithms:
        algo_data = df_ofast[df_ofast['Algorithm'] == algo]
        times = algo_data.groupby('DataSize')['ExecutionTime'].mean()
        
        # 拟合 n log n 曲线
        x_log = [s * np.log2(s) for s in sizes]
        coeff = np.polyfit(x_log, times, 1)
        fit_times = np.polyval(coeff, x_log)
        
        ax.plot(sizes, times, 'o-', label=f'{algo} (actual)', linewidth=2, markersize=6)
        ax.plot(sizes, fit_times, '--', label=f'{algo} (O(n log n) fit)', alpha=0.7)
    
    ax.set_xlabel('Data Size')
    ax.set_ylabel('Execution Time (seconds)')
    ax.set_title('Time Complexity Analysis\nComparison with O(n log n) Theoretical Complexity', 
                 fontsize=14, fontweight='bold')
    ax.set_xscale('log')
    ax.set_yscale('log')
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('../results/charts/scalability_analysis.png', dpi=300, bbox_inches='tight')
    plt.close()

def generate_report(df):
    """生成文本报告"""
    
    report_file = "../results/performance_report.txt"
    
    with open(report_file, 'w') as f:
        f.write("SORTING ALGORITHMS PERFORMANCE REPORT\n")
        f.write("=" * 50 + "\n\n")
        
        # 最佳性能分析
        f.write("BEST PERFORMANCE ANALYSIS (100,000 elements):\n")
        f.write("-" * 40 + "\n")
        
        df_100k = df[df['DataSize'] == 100000]
        best_per_algo = df_100k.groupby(['Algorithm', 'Optimization'])['ExecutionTime'].mean().unstack()
        
        for algo in best_per_algo.index:
            best_opt = best_per_algo.loc[algo].idxmin()
            best_time = best_per_algo.loc[algo].min()
            f.write(f"{algo:20} | Best: {best_opt:4} | Time: {best_time:.4f}s\n")
        
        f.write("\n")
        
        # 优化效果分析
        f.write("OPTIMIZATION EFFECTIVENESS:\n")
        f.write("-" * 40 + "\n")
        
        for algo in ['quick_recursive', 'merge_parallel']:
            o0_time = df_100k[(df_100k['Algorithm'] == algo) & (df_100k['Optimization'] == 'O0')]['ExecutionTime'].mean()
            ofast_time = df_100k[(df_100k['Algorithm'] == algo) & (df_100k['Optimization'] == 'Ofast')]['ExecutionTime'].mean()
            improvement = (o0_time / ofast_time - 1) * 100
            f.write(f"{algo:20} | O0: {o0_time:.4f}s | Ofast: {ofast_time:.4f}s | Improvement: {improvement:5.1f}%\n")
        
        f.write("\n")
        
        # 并行化收益
        f.write("PARALLELIZATION BENEFITS (O3 optimization):\n")
        f.write("-" * 40 + "\n")
        
        df_o3 = df[df['Optimization'] == 'O3']
        for size in [10000, 100000, 200000]:
            seq_time = df_o3[(df_o3['Algorithm'] == 'merge_sequential') & (df_o3['DataSize'] == size)]['ExecutionTime'].mean()
            par_time = df_o3[(df_o3['Algorithm'] == 'merge_parallel') & (df_o3['DataSize'] == size)]['ExecutionTime'].mean()
            speedup = seq_time / par_time
            f.write(f"Size {size:6} | Sequential: {seq_time:.4f}s | Parallel: {par_time:.4f}s | Speedup: {speedup:.2f}x\n")
    
    print(f"Report generated: {report_file}")

if __name__ == "__main__":
    # 确保图表目录存在
    os.makedirs('../results/charts', exist_ok=True)
    
    analyze_performance()
    
    # 生成报告
    results_file = "../results/performance_combined.csv"
    if os.path.exists(results_file):
        df = pd.read_csv(results_file)
        generate_report(df)
