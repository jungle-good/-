#!/usr/bin/env python3
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os
from scipy import stats

# 设置matplotlib样式
plt.style.use('default')
plt.rcParams['font.sans-serif'] = ['DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

def create_comprehensive_visualizations():
    """创建全面的可视化图表 - 不依赖seaborn版本"""
    
    print("=== Creating Comprehensive Visualizations (No Seaborn) ===")
    
    # 检查数据文件
    data_files = {
        'raw': 'results/raw_performance_data.csv',
        'stats': 'results/performance_statistics.csv', 
        'complexity': 'results/time_complexity_analysis.csv'
    }
    
    # 确保目录存在
    os.makedirs('results/charts', exist_ok=True)
    
    # 读取数据
    datasets = {}
    for name, filepath in data_files.items():
        if os.path.exists(filepath):
            datasets[name] = pd.read_csv(filepath)
            print(f"Loaded {len(datasets[name])} records from {filepath}")
        else:
            print(f"Warning: {filepath} not found")
    
    # 如果没有原始数据，使用performance_combined.csv
    if 'raw' not in datasets and os.path.exists('results/performance_combined.csv'):
        print("Using performance_combined.csv as data source")
        datasets['raw'] = pd.read_csv('results/performance_combined.csv')
    
    if 'raw' not in datasets:
        print("No data available for visualization")
        return
    
    df = datasets['raw']
    
    # 创建所有图表
    create_performance_comparison_charts(df)
    create_optimization_effect_charts(df)
    create_time_complexity_charts(df, datasets.get('complexity'))
    create_scalability_analysis(df)
    create_radar_summary_chart(df)
    
    print("All visualizations completed!")

def create_performance_comparison_charts(df):
    """创建性能对比图表"""
    
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(20, 16))
    fig.suptitle('Sorting Algorithms Performance Comprehensive Analysis', fontsize=16, fontweight='bold')
    
    # 1. 不同优化级别的性能对比
    pivot_data = df.pivot_table(index='Optimization', columns='Algorithm', 
                               values='ExecutionTime', aggfunc='mean')
    
    # 使用matplotlib颜色
    colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']
    pivot_data.plot(kind='bar', ax=ax1, alpha=0.8, color=colors[:len(pivot_data.columns)])
    ax1.set_title('A. Performance by Optimization Level\n(Average Across All Data Sizes)', 
                  fontsize=12, fontweight='bold')
    ax1.set_ylabel('Execution Time (seconds)')
    ax1.legend(title='Algorithm')
    ax1.grid(True, alpha=0.3)
    ax1.tick_params(axis='x', rotation=45)
    
    # 2. 数据规模对性能的影响
    sizes = sorted(df['DataSize'].unique())
    algorithms = df['Algorithm'].unique()
    colors = ['blue', 'orange', 'green', 'red', 'purple']
    
    for i, algo in enumerate(algorithms):
        algo_data = df[df['Algorithm'] == algo]
        ofast_data = algo_data[algo_data['Optimization'] == 'Ofast']
        if not ofast_data.empty:
            times = ofast_data.groupby('DataSize')['ExecutionTime'].mean()
            ax2.loglog(sizes, [times.get(s, 0) for s in sizes], 'o-', 
                      label=algo, markersize=6, color=colors[i % len(colors)])
    
    ax2.set_xlabel('Data Size (log scale)')
    ax2.set_ylabel('Execution Time - Ofast (seconds, log scale)')
    ax2.set_title('B. Algorithm Scalability\n(Ofast Optimization)', fontsize=12, fontweight='bold')
    ax2.legend()
    ax2.grid(True, alpha=0.3, which='both')
    
    # 3. 优化级别对性能的影响（热力图）
    heatmap_data = df.pivot_table(index='Algorithm', columns='Optimization', 
                                 values='ExecutionTime', aggfunc='mean')
    
    im = ax3.imshow(heatmap_data.values, cmap='YlOrRd', aspect='auto')
    ax3.set_xticks(range(len(heatmap_data.columns)))
    ax3.set_yticks(range(len(heatmap_data.index)))
    ax3.set_xticklabels(heatmap_data.columns)
    ax3.set_yticklabels(heatmap_data.index)
    ax3.set_title('C. Performance Heatmap\n(Darker = Slower)', fontsize=12, fontweight='bold')
    
    # 添加数值标签
    for i in range(len(heatmap_data.index)):
        for j in range(len(heatmap_data.columns)):
            text = ax3.text(j, i, f'{heatmap_data.iloc[i, j]:.4f}',
                           ha="center", va="center", color="black", fontsize=8)
    
    # 4. 性能提升比例
    improvement_data = []
    for algo in algorithms:
        o0_times = df[(df['Algorithm'] == algo) & (df['Optimization'] == 'O0')]['ExecutionTime']
        ofast_times = df[(df['Algorithm'] == algo) & (df['Optimization'] == 'Ofast')]['ExecutionTime']
        
        if len(o0_times) > 0 and len(ofast_times) > 0:
            improvement = (o0_times.mean() / ofast_times.mean() - 1) * 100
            improvement_data.append({'Algorithm': algo, 'Improvement': improvement})
    
    if improvement_data:
        improvement_df = pd.DataFrame(improvement_data)
        improvement_df = improvement_df.sort_values('Improvement', ascending=False)
        
        colors = ['#2ecc71', '#27ae60', '#229954', '#1e8449', '#145a32']
        bars = ax4.bar(improvement_df['Algorithm'], improvement_df['Improvement'], 
                      color=colors[:len(improvement_df)])
        ax4.set_title('D. Performance Improvement (O0 → Ofast)', fontsize=12, fontweight='bold')
        ax4.set_ylabel('Improvement (%)')
        ax4.tick_params(axis='x', rotation=45)
        ax4.grid(True, alpha=0.3)
        
        for bar, imp in zip(bars, improvement_df['Improvement']):
            ax4.text(bar.get_x() + bar.get_width()/2., bar.get_height() + 1,
                    f'{imp:.1f}%', ha='center', va='bottom', fontweight='bold')
    
    plt.tight_layout()
    plt.savefig('results/charts/performance_comprehensive.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Created: results/charts/performance_comprehensive.png")

def create_optimization_effect_charts(df):
    """创建优化效果分析图表"""
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
    
    # 1. 优化级别对每个算法的影响
    algorithms = df['Algorithm'].unique()
    optimizations = ['O0', 'O1', 'O2', 'O3', 'Ofast']
    colors = ['blue', 'orange', 'green', 'red', 'purple']
    
    for i, algo in enumerate(algorithms):
        algo_data = df[df['Algorithm'] == algo]
        times = []
        for opt in optimizations:
            opt_data = algo_data[algo_data['Optimization'] == opt]
            times.append(opt_data['ExecutionTime'].mean() if len(opt_data) > 0 else 0)
        
        ax1.plot(optimizations, times, 'o-', label=algo, linewidth=2, 
                markersize=6, color=colors[i % len(colors)])
    
    ax1.set_xlabel('Optimization Level')
    ax1.set_ylabel('Execution Time (seconds)')
    ax1.set_title('Optimization Level Impact on Each Algorithm', fontsize=12, fontweight='bold')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # 2. 相对性能比较（以O0为基准）
    baseline_data = []
    for algo in algorithms:
        o0_time = df[(df['Algorithm'] == algo) & (df['Optimization'] == 'O0')]['ExecutionTime'].mean()
        for opt in optimizations:
            opt_time = df[(df['Algorithm'] == algo) & (df['Optimization'] == opt)]['ExecutionTime'].mean()
            relative_speed = o0_time / opt_time if opt_time > 0 else 1
            baseline_data.append({'Algorithm': algo, 'Optimization': opt, 'RelativeSpeed': relative_speed})
    
    if baseline_data:
        baseline_df = pd.DataFrame(baseline_data)
        pivot_rel = baseline_df.pivot_table(index='Algorithm', columns='Optimization', values='RelativeSpeed')
        
        x = np.arange(len(algorithms))
        width = 0.15
        
        for i, opt in enumerate(optimizations):
            ax2.bar(x + (i-2)*width, pivot_rel[opt].values, width, label=opt, alpha=0.8)
        
        ax2.set_xlabel('Algorithm')
        ax2.set_ylabel('Relative Speed (O0 = 1.0)')
        ax2.set_title('Relative Performance Compared to O0 Baseline', fontsize=12, fontweight='bold')
        ax2.set_xticks(x)
        ax2.set_xticklabels(algorithms, rotation=45)
        ax2.legend()
        ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('results/charts/optimization_analysis.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Created: results/charts/optimization_analysis.png")

def create_time_complexity_charts(df, complexity_df=None):
    """创建时间复杂度分析图表"""
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
    
    # 1. 实际运行时间与理论复杂度的对比
    ofast_data = df[df['Optimization'] == 'Ofast']
    algorithms = ofast_data['Algorithm'].unique()
    colors = ['blue', 'orange', 'green', 'red', 'purple']
    
    for i, algo in enumerate(algorithms):
        algo_data = ofast_data[ofast_data['Algorithm'] == algo]
        if len(algo_data) > 0:
            sizes = sorted(algo_data['DataSize'].unique())
            actual_times = [algo_data[algo_data['DataSize'] == s]['ExecutionTime'].mean() for s in sizes]
            
            # 理论 O(n log n) 曲线
            theoretical = [s * np.log2(s) for s in sizes]
            # 缩放理论曲线以匹配实际数据
            if len(theoretical) > 1 and len(actual_times) > 1:
                scale = np.polyfit(theoretical, actual_times, 1)[0]
                theoretical_scaled = [t * scale for t in theoretical]
                
                ax1.loglog(sizes, actual_times, 'o-', label=f'{algo} (actual)', 
                          markersize=4, color=colors[i % len(colors)])
                ax1.loglog(sizes, theoretical_scaled, '--', label=f'{algo} (O(n log n))', 
                          alpha=0.7, color=colors[i % len(colors)])
    
    ax1.set_xlabel('Data Size (log scale)')
    ax1.set_ylabel('Execution Time (seconds, log scale)')
    ax1.set_title('Actual Performance vs Theoretical O(n log n) Complexity', fontsize=12, fontweight='bold')
    ax1.legend()
    ax1.grid(True, alpha=0.3, which='both')
    
    # 2. 时间复杂度常数比较
    if complexity_df is not None and not complexity_df.empty:
        complexity_df = complexity_df.sort_values('AvgTimePerNLogN')
        colors = plt.cm.viridis(np.linspace(0, 1, len(complexity_df)))
        bars = ax2.bar(range(len(complexity_df)), complexity_df['AvgTimePerNLogN'], 
                      color=colors)
        
        ax2.set_xlabel('Algorithm/Optimization')
        ax2.set_ylabel('Time per n log n (seconds)')
        ax2.set_title('Time Complexity Constant Comparison\n(Smaller = More Efficient)', fontsize=12, fontweight='bold')
        ax2.set_xticks(range(len(complexity_df)))
        ax2.set_xticklabels([f"{row['Optimization']}/{row['Algorithm']}" for _, row in complexity_df.iterrows()], 
                           rotation=45, ha='right')
        ax2.grid(True, alpha=0.3)
        
        for bar, val in zip(bars, complexity_df['AvgTimePerNLogN']):
            ax2.text(bar.get_x() + bar.get_width()/2., bar.get_height(),
                    f'{val:.2e}', ha='center', va='bottom', fontsize=8)
    
    plt.tight_layout()
    plt.savefig('results/charts/time_complexity_analysis.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Created: results/charts/time_complexity_analysis.png")

def create_scalability_analysis(df):
    """创建可扩展性分析图表"""
    
    plt.figure(figsize=(12, 8))
    
    # 分析每个算法在Ofast优化下的可扩展性
    ofast_data = df[df['Optimization'] == 'Ofast']
    colors = ['blue', 'orange', 'green', 'red', 'purple']
    
    for i, algo in enumerate(ofast_data['Algorithm'].unique()):
        algo_data = ofast_data[ofast_data['Algorithm'] == algo]
        if len(algo_data) > 0:
            sizes = sorted(algo_data['DataSize'].unique())
            times = [algo_data[algo_data['DataSize'] == s]['ExecutionTime'].mean() for s in sizes]
            
            # 拟合曲线
            if len(sizes) >= 3:
                # 尝试 O(n log n) 拟合
                x_fit = [s * np.log2(s) for s in sizes]
                coeffs = np.polyfit(x_fit, times, 1)
                fit_times = np.polyval(coeffs, x_fit)
                
                plt.plot(sizes, times, 'o-', label=f'{algo} (actual)', 
                        linewidth=2, markersize=6, color=colors[i % len(colors)])
                plt.plot(sizes, fit_times, '--', label=f'{algo} (O(n log n) fit)', 
                        alpha=0.7, color=colors[i % len(colors)])
    
    plt.xlabel('Data Size')
    plt.ylabel('Execution Time (seconds)')
    plt.title('Algorithm Scalability Analysis with O(n log n) Fitting\n(Ofast Optimization)', 
              fontsize=12, fontweight='bold')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.xscale('log')
    plt.yscale('log')
    
    plt.tight_layout()
    plt.savefig('results/charts/scalability_analysis.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Created: results/charts/scalability_analysis.png")

def create_radar_summary_chart(df):
    """创建雷达图总结"""
    
    # 选择评估指标
    metrics = ['Performance', 'Scalability', 'OptimizationResponse', 'Consistency', 'Efficiency']
    
    # 计算每个算法的得分
    algorithm_scores = {}
    
    for algo in df['Algorithm'].unique():
        algo_data = df[df['Algorithm'] == algo]
        scores = []
        
        # 1. 性能得分（反向，时间越短得分越高）
        avg_time = algo_data['ExecutionTime'].mean()
        perf_score = 1 / (avg_time + 1e-9)  # 避免除零
        scores.append(min(perf_score * 1e6, 10))  # 标准化到0-10
        
        # 2. 可扩展性得分
        sizes = sorted(algo_data['DataSize'].unique())
        if len(sizes) >= 2:
            scalability = (algo_data[algo_data['DataSize'] == sizes[-1]]['ExecutionTime'].mean() / 
                          algo_data[algo_data['DataSize'] == sizes[0]]['ExecutionTime'].mean())
            scalability_score = 10 / (scalability / 100 + 1e-9)  # 标准化
            scores.append(min(scalability_score, 10))
        else:
            scores.append(5)
        
        # 3. 优化响应得分
        o0_time = algo_data[algo_data['Optimization'] == 'O0']['ExecutionTime'].mean()
        ofast_time = algo_data[algo_data['Optimization'] == 'Ofast']['ExecutionTime'].mean()
        optimization_score = (o0_time / ofast_time - 1) * 10 if ofast_time > 0 else 5
        scores.append(min(optimization_score, 10))
        
        # 4. 一致性得分（基于标准差）
        consistency = 1 / (algo_data['ExecutionTime'].std() + 1e-9)
        scores.append(min(consistency * 100, 10))
        
        # 5. 效率得分（基于时间复杂度常数）
        avg_time_per_element = (algo_data['ExecutionTime'] / algo_data['DataSize']).mean()
        efficiency_score = 1 / (avg_time_per_element + 1e-9)
        scores.append(min(efficiency_score * 1e7, 10))
        
        algorithm_scores[algo] = scores
    
    # 创建雷达图
    fig = plt.figure(figsize=(10, 10))
    ax = fig.add_subplot(111, polar=True)
    
    angles = np.linspace(0, 2*np.pi, len(metrics), endpoint=False).tolist()
    angles += angles[:1]  # 闭合图形
    
    colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']
    
    for i, (algo, scores) in enumerate(algorithm_scores.items()):
        values = scores + scores[:1]  # 闭合图形
        ax.plot(angles, values, 'o-', linewidth=2, label=algo, color=colors[i % len(colors)])
        ax.fill(angles, values, alpha=0.1, color=colors[i % len(colors)])
    
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(metrics)
    ax.set_ylim(0, 10)
    ax.set_yticks([2, 4, 6, 8, 10])
    ax.set_yticklabels(['2', '4', '6', '8', '10'])
    ax.grid(True)
    
    plt.title('Algorithm Characteristics Radar Chart\n(Higher Scores are Better)', 
              size=14, fontweight='bold', pad=20)
    plt.legend(loc='upper right', bbox_to_anchor=(1.3, 1.0))
    
    plt.tight_layout()
    plt.savefig('results/charts/algorithm_radar_chart.png', dpi=300, bbox_inches='tight')
    plt.close()
    print("Created: results/charts/algorithm_radar_chart.png")

if __name__ == "__main__":
    create_comprehensive_visualizations()
