import random
from datetime import datetime

class EmailFetcher:
    def __init__(self):
        self.imap_host = "imap.demo.com"
        self.imap_port = 993

    def fetch_unseen_emails(self, email_address, auth_code):
        """模拟拉取未读邮件"""
        results = []
        
        # 模拟 30% 概率有新邮件
        if random.random() < 0.3:
            num_emails = random.randint(1, 3)
            for i in range(num_emails):
                is_fraud = random.choice([True, False])
                if is_fraud:
                    subject = random.choice(["您的银行卡即将被冻结", "您有一笔贷款额度已到账", "【公检法】协助调查通知"])
                    body = f"尊敬的 {email_address} 用户，由于您的账户存在异常交易，已被临时冻结。请点击 http://fake-link.com 进行解冻操作。如不操作，账户将被永久注销并可能面临法律责任。"
                else:
                    subject = random.choice(["【京东】您的订单已发货", "周末聚餐通知", "本周工作总结报告"])
                    body = "这是一封正常的邮件内容，请查收。"

                results.append({
                    "uid": str(random.randint(1000, 9999)),
                    "mailbox": email_address,
                    "from": f"sender_{i}@demo.com",
                    "subject": subject,
                    "body": body,
                    "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                })
                
        return results

