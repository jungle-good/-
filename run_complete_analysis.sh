#!/bin/bash

echo "=== Complete Sorting Algorithms Analysis Pipeline ==="
echo "This will run the entire data collection, processing, and visualization pipeline."
echo ""

cd "$(dirname "$0")/.." || exit 1

# 创建目录
mkdir -p results/charts data

# 步骤1: 数据收集
echo "Step 1: Collecting performance data..."
./scripts/collect_performance_data.sh

# 步骤2: 数据处理
echo ""
echo "Step 2: Processing performance data..."
python3 scripts/process_performance_data.py

# 步骤3: 可视化
echo ""
echo "Step 3: Creating visualizations..."
python3 scripts/advanced_visualization.py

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
echo "  results/raw_performance_data.csv"
echo "  results/performance_statistics.csv" 
echo "  results/time_complexity_analysis.csv"
echo "  results/comprehensive_analysis_report.txt"
echo "  results/performance_report.txt"
echo "  results/charts/*.png (multiple visualization files)"
echo ""
echo "View comprehensive report:"
echo "  cat results/comprehensive_analysis_report.txt"
echo ""
echo "View all charts:"
echo "  ls -la results/charts/"
