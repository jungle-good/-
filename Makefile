# Makefile for Sorting Algorithms Project

CC = gcc
CFLAGS = -fopenmp -Wall -Wextra
SRCDIR = src
SOURCES = $(SRCDIR)/quick_sort.c $(SRCDIR)/merge_sort.c $(SRCDIR)/test_utils.c $(SRCDIR)/main.c
TARGET = sort_test
VENV = myenv

# 不同优化级别目标
all: O0 O1 O2 O3 Ofast

O0:
	$(CC) $(CFLAGS) -O0 -I$(SRCDIR) $(SOURCES) -o $(TARGET)_O0

O1:
	$(CC) $(CFLAGS) -O1 -I$(SRCDIR) $(SOURCES) -o $(TARGET)_O1

O2:
	$(CC) $(CFLAGS) -O2 -I$(SRCDIR) $(SOURCES) -o $(TARGET)_O2

O3:
	$(CC) $(CFLAGS) -O3 -I$(SRCDIR) $(SOURCES) -o $(TARGET)_O3

Ofast:
	$(CC) $(CFLAGS) -Ofast -I$(SRCDIR) $(SOURCES) -o $(TARGET)_Ofast

# 快速编译（仅O2优化）
quick:
	$(CC) $(CFLAGS) -O2 -I$(SRCDIR) $(SOURCES) -o $(TARGET)

# 调试版本
debug:
	$(CC) $(CFLAGS) -O0 -g -I$(SRCDIR) $(SOURCES) -o $(TARGET)_debug

# 性能测试
performance: all
	@echo "Running performance tests..."
	@./scripts/run_performance_test.sh

# 编译所有版本
compile-all:
	@./scripts/compile_all.sh

# 分析结果（使用虚拟环境）
analyze:
	@echo "Analyzing results..."
	@source $(VENV)/bin/activate && cd scripts && python3 analyze_results.py

# 简化分析（使用虚拟环境）
analyze-simple:
	@echo "Running simple analysis..."
	@source $(VENV)/bin/activate && cd scripts && python3 simple_analyze.py

# 设置虚拟环境
setup-venv:
	@echo "Setting up Python virtual environment..."
	python3 -m venv $(VENV)
	@echo "Installing required packages..."
	. $(VENV)/bin/activate && pip install pandas matplotlib numpy seaborn
	@echo "Virtual environment setup complete"

# 清理
clean:
	rm -f $(TARGET) $(TARGET)_O0 $(TARGET)_O1 $(TARGET)_O2 $(TARGET)_O3 $(TARGET)_Ofast $(TARGET)_debug
	rm -f data/test_data_*.txt
	rm -f results/*.csv results/charts/*.png results/*.txt

# 完整清理（包括虚拟环境）
clean-all: clean
	rm -rf $(VENV)

# 完整测试流程
full-test: setup-venv clean compile-all performance analyze
	@echo "Full test completed!"

.PHONY: all clean performance analyze full-test compile-all analyze-simple setup-venv clean-all

# 完整数据分析流程
full-analysis:
	@echo "Running complete analysis pipeline..."
	@./scripts/run_complete_analysis.sh

# 仅数据收集
collect-data:
	@echo "Collecting performance data..."
	@./scripts/collect_performance_data.sh

# 仅数据处理
process-data:
	@echo "Processing performance data..."
	@python3 scripts/process_performance_data.py

# 仅可视化
visualize:
	@echo "Creating visualizations..."
	@python3 scripts/advanced_visualization.py

# 查看报告
view-report:
	@cat results/comprehensive_analysis_report.txt 2>/dev/null || echo "No report found. Run 'make full-analysis' first."

# 查看图表
view-charts:
	@ls -la results/charts/ 2>/dev/null || echo "No charts found. Run 'make full-analysis' first."

# 简单完整数据分析流程（不依赖seaborn）
full-analysis-simple:
	@echo "Running complete analysis pipeline (simple version)..."
	@./scripts/run_complete_analysis_simple.sh

# 简单可视化
visualize-simple:
	@echo "Creating visualizations (simple version)..."
	@python3 scripts/visualization_no_seaborn.py
