import random

class FraudDetectionEngine:
    def __init__(self, config_obj):
        self.cfg = config_obj

    def detect(self, text, use_qwen3=False):
        results = {
            "is_fraud": False,
            "trigger_models": [],
            "details": {}
        }
        
        # 模拟模型检测
        m_list = ["LightGBM", "TextCNN", "BERT"]
        if use_qwen3:
            m_list.append("Qwen3")
            
        labels = ["公检法诈骗", "贷款诈骗", "客服诈骗", "熟人诈骗"]
        
        # 简单模拟：如果文本包含“钱”、“账号”等敏感词汇，提高诈骗概率
        suspect_words = ["钱", "账号", "转账", "中奖", "验证码", "安全账户"]
        base_prob = 0.1
        if any(w in text for w in suspect_words):
            base_prob = 0.8
            
        for name in m_list:
            # 随机加减一点概率
            prob = min(max(base_prob + random.uniform(-0.1, 0.2), 0.0), 1.0)
            t_name = random.choice(labels) if prob > 0.5 else "正常"
            
            results["details"][name] = {"prob": prob, "type": t_name}
            if prob >= self.cfg.FRAUD_THRESHOLD:
                results["is_fraud"] = True
                results["trigger_models"].append(name)
                
        return results

