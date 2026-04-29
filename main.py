import time
from agents.diag_agent import DiagnosticAgent
from tools.sys_tools import fetch_zabbix_alert

def main():
    print("[System] 正在监听 Zabbix 告警流水...")
    # 模拟接收到一个 Zabbix 7.0 数据库鉴权告警
    alert = fetch_zabbix_alert()
    print(f"[Alert] 触发告警: {alert['trigger_name']}")

    agent = DiagnosticAgent()
    print("[Agent] 启动长链推理诊断任务...")
    
    result = agent.run_diagnostic(alert)
    
    print("\n" + "="*30)
    print("【最终诊断报告】")
    print(result)
    print("="*30)

if __name__ == "__main__":
    main()
