import re
import subprocess
import os
import sys

class CircuitAnalysisAgent:
    """复杂系统与电路自动化推演 Agent (MVP)"""
    
    def __init__(self):
        self.knowledge_base = {
            "RC电路": "传递函数 H(s) = 1 / (RCs + 1)。"
        }

    def call_llm_mock(self, prompt):
        return """推导过程如下，准备执行仿真：
```python
import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

# 定义 RC 参数
R, C = 1000, 1e-6
tau = R * C

# 构建系统并计算伯德图
system = signal.TransferFunction([1], [tau, 1])
w, mag, phase = signal.bode(system)

# 绘图
plt.figure(figsize=(8, 4))
plt.semilogx(w, mag)
plt.title('Bode Plot - Magnitude')
plt.grid(True)
plt.savefig('bode_result.png')
print("仿真成功，伯德图已保存为 bode_result.png")
```"""

    def run_simulation(self):
        print(">> 正在推演并生成代码...")
        response = self.call_llm_mock("")
        
        print(">> 正在提取代码并沙盒运行...")
        match = re.search(r"```python\n(.*?)\n```", response, re.DOTALL)
        if match:
            code = match.group(1)
            with open("temp_sim.py", "w", encoding="utf-8") as f:
                f.write(code)
            
            # 运行提取出的代码
            subprocess.run([sys.executable, "temp_sim.py"])
            if os.path.exists("temp_sim.py"):
                os.remove("temp_sim.py")

if __name__ == "__main__":
    agent = CircuitAnalysisAgent()
    agent.run_simulation()
