class DiagnosticAgent:
    def __init__(self):
        self.role = "高级运维架构师"
        
    def run_diagnostic(self, alert):
        print(" -> [思考] 发现 Zabbix 7.0 无法连接 MySQL。")
        print(" -> [动作] 调用 'Check_DB_Auth_Plugin' 工具。")
        time_sim()
        
        print(" -> [观察] 发现用户 'zabbix' 使用了 caching_sha2_password。")
        print(" -> [检索] RAG 知识库提示：Zabbix 7.0 在某些 PHP 环境下需要 mysql_native_password。")
        time_sim()
        
        return "根因：数据库鉴权插件不兼容。建议：执行 ALTER USER 'zabbix'@'localhost' IDENTIFIED WITH mysql_native_password BY 'password';"

def time_sim():
    import time
    time.sleep(1)
