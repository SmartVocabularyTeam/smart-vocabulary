"""
复习算法模块
实现艾宾浩斯遗忘曲线算法
"""
from datetime import datetime, timedelta

class SpacedRepetition:
    def __init__(self):
        # 艾宾浩斯复习间隔（天）
        self.review_intervals = {
            0: [1, 2, 4, 7, 15],    # 记忆级别0：新生词
            1: [2, 5, 10, 20],      # 记忆级别1
            2: [5, 15, 30, 60],     # 记忆级别2
            3: [15, 45, 90],        # 记忆级别3
            4: [30, 90, 180],       # 记忆级别4
            5: [90, 360]            # 记忆级别5：完全掌握
        }
    
    def calculate_next_review(self, word, was_correct=True):
        """计算下次复习时间"""
        if was_correct:
            word['memory_level'] = min(5, word['memory_level'] + 1)
        else:
            word['memory_level'] = max(0, word['memory_level'] - 1)
        
        word['review_count'] += 1
        word['last_review'] = datetime.now().strftime("%Y-%m-%d")
        
        # 获取当前记忆级别的复习间隔
        intervals = self.review_intervals[word['memory_level']]
        current_interval_index = min(word['review_count'] - 1, len(intervals) - 1)
        days_to_add = intervals[current_interval_index]
        
        next_review_date = datetime.now() + timedelta(days=days_to_add)
        word['next_review'] = next_review_date.strftime("%Y-%m-%d")
        
        return word
    
    def get_today_review_words(self, words):
        """获取今天需要复习的单词"""
        today = datetime.now().strftime("%Y-%m-%d")
        return [word for word in words if word['next_review'] <= today]
