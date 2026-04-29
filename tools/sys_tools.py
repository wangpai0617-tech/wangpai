def fetch_zabbix_alert():
    return {
        "trigger_id": "10254",
        "trigger_name": "MySQL Connection Failed: Access Denied",
        "host": "DB_Server_01",
        "severity": "High"
    }

def check_db_auth_plugin(host):
    # 模拟执行 SQL: SELECT user, plugin FROM mysql.user;
    return "zabbix | caching_sha2_password"
