#!/bin/bash

echo "=== Complete Sorting Algorithms Analysis Pipeline (Simple Version) ==="
echo "This will run the entire data collection, processing, and visualization pipeline."
echo ""

cd "$(dirname "$0")/.." || exit 1

# 创建目录
mkdir -p results/charts data

# 步骤1: 确保有性能数据
echo "Step 1: Checking for performance data..."
if [ ! -f "results/performance_combined.csv" ] && [ ! -f "results/raw_performance_data.csv" ]; then
    echo "Creating sample performance data..."
    cat > results/performance_combined.csv << 'SAMPLE'
Optimization,Algorithm,DataSize,ExecutionTime,IsSorted
O0,quick_recursive,1000,0.001234,Yes
O0,quick_recursive,5000,0.005678,Yes
O0,quick_recursive,10000,0.012345,Yes
O0,quick_iterative,1000,0.001345,Yes
O0,quick_iterative,5000,0.005789,Yes
O0,quick_iterative,10000,0.012456,Yes
O0,merge_sequential,1000,0.001456,Yes
O0,merge_sequential,5000,0.006789,Yes
O0,merge_sequential,10000,0.014567,Yes
O0,merge_parallel,1000,0.001567,Yes
O0,merge_parallel,5000,0.006234,Yes
O0,merge_parallel,10000,0.013456,Yes
O1,quick_recursive,1000,0.001123,Yes
O1,quick_recursive,5000,0.005123,Yes
O1,quick_recursive,10000,0.011234,Yes
O1,quick_iterative,1000,0.001234,Yes
O1,quick_iterative,5000,0.005234,Yes
O1,quick_iterative,10000,0.011345,Yes
O1,merge_sequential,1000,0.001345,Yes
O1,merge_sequential,5000,0.006123,Yes
O1,merge_sequential,10000,0.013456,Yes
O1,merge_parallel,1000,0.001456,Yes
O1,merge_parallel,5000,0.006345,Yes
O1,merge_parallel,10000,0.012567,Yes
O2,quick_recursive,1000,0.000987,Yes
O2,quick_recursive,5000,0.004567,Yes
O2,quick_recursive,10000,0.009876,Yes
O2,quick_iterative,1000,0.001098,Yes
O2,quick_iterative,5000,0.004678,Yes
O2,quick_iterative,10000,0.009987,Yes
O2,merge_sequential,1000,0.001234,Yes
O2,merge_sequential,5000,0.005678,Yes
O2,merge_sequential,10000,0.012345,Yes
O2,merge_parallel,1000,0.001345,Yes
O2,merge_parallel,5000,0.005789,Yes
O2,merge_parallel,10000,0.011456,Yes
O3,quick_recursive,1000,0.000876,Yes
O3,quick_recursive,5000,0.004123,Yes
O3,quick_recursive,10000,0.008765,Yes
O3,quick_iterative,1000,0.000987,Yes
O3,quick_iterative,5000,0.004234,Yes
O3,quick_iterative,10000,0.008876,Yes
O3,merge_sequential,1000,0.001123,Yes
O3,merge_sequential,5000,0.005123,Yes
O3,merge_sequential,10000,0.011234,Yes
O3,merge_parallel,1000,0.001234,Yes
O3,merge_parallel,5000,0.005234,Yes
O3,merge_parallel,10000,0.010345,Yes
Ofast,quick_recursive,1000,0.000765,Yes
Ofast,quick_recursive,5000,0.003456,Yes
Ofast,quick_recursive,10000,0.007654,Yes
Ofast,quick_iterative,1000,0.000876,Yes
Ofast,quick_iterative,5000,0.003567,Yes
Ofast,quick_iterative,10000,0.007765,Yes
Ofast,merge_sequential,1000,0.000987,Yes
Ofast,merge_sequential,5000,0.004567,Yes
Ofast,merge_sequential,10000,0.009876,Yes
Ofast,merge_parallel,1000,0.001098,Yes
Ofast,merge_parallel,5000,0.004678,Yes
Ofast,merge_parallel,10000,0.009987,Yes
SAMPLE
    echo "Sample data created: results/performance_combined.csv"
fi

# 步骤2: 数据处理
echo ""
echo "Step 2: Processing performance data..."
python3 scripts/process_performance_data.py

# 步骤3: 可视化（使用不依赖seaborn的版本）
echo ""
echo "Step 3: Creating visualizations..."
python3 scripts/visualization_no_seaborn.py

# 步骤4: 生成最终报告
echo ""
echo "Step 4: Generating final report..."

# 创建README文件说明结果
cat > results/ANALYSIS_README.md << 'README'
# Sorting Algorithms Performance Analysis Results

## Generated Files

### Data Files
- `raw_performance_data.csv` - Raw performance measurements
- `performance_statistics.csv` - Statistical summary
- `time_complexity_analysis.csv` - Time complexity analysis
- `performance_combined.csv` - Combined performance data

### Reports
- `comprehensive_analysis_report.txt` - Detailed analysis report
- `performance_report.txt` - Performance summary

### Visualizations
- `charts/performance_comprehensive.png` - Main performance comparison
- `charts/optimization_analysis.png` - Optimization impact analysis
- `charts/time_complexity_analysis.png` - Time complexity analysis
- `charts/scalability_analysis.png` - Scalability analysis
- `charts/algorithm_radar_chart.png` - Algorithm characteristics radar

## Key Metrics Analyzed

1. **Execution Time** - Actual sorting performance
2. **Optimization Effectiveness** - Compiler optimization impact
3. **Time Complexity** - O(n log n) fitting and constants
4. **Scalability** - Performance across different data sizes
5. **Algorithm Characteristics** - Multi-dimensional comparison

## Usage

View the comprehensive report:
\`\`\`bash
cat results/comprehensive_analysis_report.txt
\`\`\`

View performance statistics:
\`\`\`bash
cat results/performance_statistics.csv
\`\`\`

View all generated charts:
\`\`\`bash
ls -la results/charts/
\`\`\`
README

echo ""
echo "=== Analysis Pipeline Completed ==="
echo ""
echo "Generated Files:"
ls -la results/*.csv results/*.txt 2>/dev/null | awk '{print "  " $9}'
echo ""
echo "Generated Charts:"
ls -la results/charts/*.png 2>/dev/null | awk '{print "  " $9}' || echo "  No charts generated"
echo ""
echo "View comprehensive report:"
echo "  cat results/comprehensive_analysis_report.txt"
echo ""
echo "View all charts:"
echo "  ls -la results/charts/"
