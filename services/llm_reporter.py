import json
import os
import config
from datetime import datetime
import random

class LLMReporter:
    def __init__(self, cfg):
        self.cfg = cfg

    def generate_report(self, email_data, detection_results):
        """
        生成两份报告：用户告警信 和 系统存档报告 (模拟版本)
        """
        # 生成模拟的告警邮件
        alert_mail = f"【系统警告】您好，您收到的一封来自 {email_data.get('from')} 的邮件已被系统拦截。\n该邮件可能属于网络电信诈骗，请注意防范风险。请勿点击任何未知链接或向陌生账户汇款！"
        
        # 提取其中一个触发的欺诈类型
        fraud_type = "网络诈骗"
        if detection_results.get("details"):
            for model, details in detection_results.get("details", {}).items():
                if details.get("type") and details.get("type") != "正常":
                    fraud_type = details.get("type")
                    break

        # 生成模拟的 JSON 报告
        json_report = {
          "intercept_time": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
          "user_mailbox": email_data.get('mailbox'),
          "raw_content_summary": email_data.get('subject', '无主题'),
          "fraud_type": fraud_type,
          "confidence_avg": str(round(random.uniform(0.85, 0.99), 2)),
          "user_alert_content": alert_mail,
          "similar_cases_suggest": "近期多发此类案件，请提高警惕。"
        }
        
        return alert_mail, json_report

