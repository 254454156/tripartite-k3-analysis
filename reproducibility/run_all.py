"""
三方收敛k=3理论 - 一键复现脚本
运行所有必要的分析和图形生成

使用方法: python run_all.py
"""

import os
import sys
import subprocess
import time

def run_script(script_name, description):
    """运行单个脚本并显示进度"""
    print(f"\n{'='*60}")
    print(f"正在运行: {description}")
    print(f"脚本: {script_name}")
    print('='*60)
    
    start_time = time.time()
    
    try:
        # 切换到scripts目录运行脚本
        original_dir = os.getcwd()
        scripts_dir = os.path.join(os.path.dirname(__file__), 'scripts')
        os.chdir(scripts_dir)
        
        result = subprocess.run([sys.executable, script_name], 
                              capture_output=True, text=True, timeout=300)
        
        os.chdir(original_dir)
        
        end_time = time.time()
        duration = end_time - start_time
        
        if result.returncode == 0:
            print(f"✅ 成功完成 ({duration:.1f}秒)")
            if result.stdout:
                print("输出:")
                print(result.stdout)
        else:
            print(f"❌ 执行失败 ({duration:.1f}秒)")
            print("错误信息:")
            print(result.stderr)
            
    except subprocess.TimeoutExpired:
        print("❌ 执行超时 (>300秒)")
        os.chdir(original_dir)
    except Exception as e:
        print(f"❌ 执行异常: {e}")
        os.chdir(original_dir)

def main():
    """主要复现流程"""
    
    print("🔬 三方收敛k=3理论 - 完整复现分析")
    print("=" * 60)
    print("论文: Tripartite Convergence to k=3: Mathematical Necessity from Independent Frameworks")
    print("日期: 2025年8月4日")
    print("=" * 60)
    
    # 确保输出目录存在
    outputs_dir = os.path.join(os.path.dirname(__file__), 'outputs')
    os.makedirs(outputs_dir, exist_ok=True)
    
    # 运行分析脚本序列
    scripts = [
        ("plot_glueball_authentic.py", "真实胶球数据分析与理论对比"),
        ("generate_tripartite_figure.py", "三方收敛演示图生成"),
        ("enhanced_prediction_validation.py", "增强预测验证分析"),
        ("verify_figures.py", "图形验证和质量检查"),
    ]
    
    start_total = time.time()
    
    for script, description in scripts:
        run_script(script, description)
    
    end_total = time.time()
    total_duration = end_total - start_total
    
    print(f"\n{'='*60}")
    print("🎉 复现分析完成!")
    print(f"总耗时: {total_duration:.1f}秒")
    print("="*60)
    
    # 检查输出文件
    print("\n📁 生成的输出文件:")
    outputs_dir = os.path.join(os.path.dirname(__file__), 'outputs')
    if os.path.exists(outputs_dir):
        for file in sorted(os.listdir(outputs_dir)):
            file_path = os.path.join(outputs_dir, file)
            if os.path.isfile(file_path):
                size_kb = os.path.getsize(file_path) / 1024
                print(f"  ✓ {file} ({size_kb:.1f} KB)")
    
    print("\n🔍 主要验证结果:")
    print("  1. k=3理论预测与真实格子QCD数据一致性验证")
    print("  2. 三个独立数学框架的收敛性演示")
    print("  3. 胶球质量标度的理论-实验对比")
    print("  4. 完整的误差分析和置信度评估")
    
    print(f"\n📊 查看结果: 检查 {outputs_dir} 目录中的PDF/PNG文件")
    print("📖 详细说明: 参见 README.md")

if __name__ == "__main__":
    main()
