#!/usr/bin/env python3
"""
简单验证脚本 - 检查authentic数据是否正确加载和显示
"""

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

def verify_data():
    """验证数据文件和基本绘图功能"""
    
    print("=== 验证authentic数据文件 ===")
    
    # 加载数据
    su3_df = pd.read_csv('../data/su3_glueballs_authentic.csv')
    su4_df = pd.read_csv('../data/su4_spectrum_authentic.csv') 
    su5_df = pd.read_csv('../data/su5_spectrum_authentic.csv')
    
    print("OK SU(3) 数据: {} 个态".format(len(su3_df)))
    print("OK SU(4) 数据: {} 个态".format(len(su4_df)))
    print("OK SU(5) 数据: {} 个态".format(len(su5_df)))    # 检查关键胶球态
    key_states = ['0^{++}', '2^{++}', '0^{-+}']
    state_mapping = {'0^{++}': '0++', '2^{++}': '2++', '0^{-+}': '0-+'}
    
    print("\n=== 检查关键态数据 ===")
    for state in key_states:
        # SU(3)
        su3_data = su3_df[su3_df['jpc'] == state]
        if not su3_data.empty:
            mass = su3_data.iloc[0]['mass_gev']
            error = su3_data.iloc[0]['error_gev']
            print(f"SU(3) {state}: {mass:.3f} ± {error:.3f} GeV")
        
        # SU(4) 
        su4_data = su4_df[su4_df['jpc'] == state_mapping[state]]
        if not su4_data.empty:
            mass = su4_data.iloc[0]['mass_gev']
            error = su4_data.iloc[0]['error_gev']
            print(f"SU(4) {state_mapping[state]}: {mass:.3f} ± {error:.3f} GeV")
            
        # SU(5)
        su5_data = su5_df[su5_df['jpc'] == state_mapping[state]]
        if not su5_data.empty:
            mass = su5_data.iloc[0]['mass_gev']
            error = su5_data.iloc[0]['error_gev']
            print(f"SU(5) {state_mapping[state]}: {mass:.3f} ± {error:.3f} GeV")
        
        print()
    
    print("=== 创建简单验证图片 ===")
    
    # 创建一个简单的验证图
    fig, ax = plt.subplots(figsize=(8, 6))
    
    # 绘制一些测试数据点
    nc_values = [3, 4, 5]
    test_masses = [1.653, 1.70, 1.75]  # 0++ 胶球质量
    
    ax.plot(nc_values, test_masses, 'ro-', markersize=8, linewidth=2, label='Test Data')
    ax.axvline(x=3, color='green', linestyle='--', alpha=0.7, label='k=3 Prediction')
    
    ax.set_xlabel('Number of Colors (Nc)')
    ax.set_ylabel('Mass (GeV)')
    ax.set_title('验证图 - Glueball Mass Scaling')
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    # 保存验证图
    plt.savefig('../outputs/verification_test.pdf', dpi=300, bbox_inches='tight')
    print("OK 验证图保存为: ../outputs/verification_test.pdf")
    
    plt.close()
    
    print("\n=== 验证完成 ===")
    print("如果您看到这个输出，说明数据加载和matplotlib都工作正常!")

if __name__ == "__main__":
    verify_data()
