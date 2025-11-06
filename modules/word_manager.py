"""
单词管理模块
负责单词的增删改查操作
"""
import json
import os
from datetime import datetime

class WordManager:
    def __init__(self, data_file="data/words.json"):
        self.data_file = data_file
        self.words = []
        self.load_words()
    
    def load_words(self):
        """从文件加载单词数据"""
        try:
            if os.path.exists(self.data_file):
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    self.words = json.load(f)
                print(f"成功加载 {len(self.words)} 个单词")
            else:
                self.words = []
                print("数据文件不存在，已创建空单词列表")
        except Exception as e:
            print(f"加载单词数据失败: {e}")
            self.words = []
    
    def save_words(self):
        """保存单词数据到文件"""
        try:
            # 确保数据目录存在
            os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
            
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(self.words, f, ensure_ascii=False, indent=2)
            print(f"成功保存 {len(self.words)} 个单词")
            return True
        except Exception as e:
            print(f"保存单词数据失败: {e}")
            return False
    
    def add_word(self, word, meaning, example=""):
        """添加新单词"""
        new_word = {
            "word": word,
            "meaning": meaning,
            "example": example,
            "add_date": datetime.now().strftime("%Y-%m-%d"),
            "review_count": 0,
            "correct_count": 0,
            "memory_level": 0,
            "last_review": None,
            "next_review": datetime.now().strftime("%Y-%m-%d")
        }
        self.words.append(new_word)
        self.save_words()
        print(f"添加单词: {word}")
        return new_word
    
    def get_all_words(self):
        """获取所有单词"""
        return self.words
    
    def get_word_count(self):
        """获取单词总数"""
        return len(self.words)
    
    def delete_word(self, word):
        """删除单词"""
        original_count = len(self.words)
        self.words = [w for w in self.words if w['word'] != word]
        if len(self.words) < original_count:
            self.save_words()
            print(f"删除单词: {word}")
            return True
        return False

# 测试代码
if __name__ == "__main__":
    # 测试单词管理功能
    manager = WordManager()
    print(f"当前单词数: {manager.get_word_count()}")
    
    # 测试添加单词
    test_word = manager.add_word("python", "编程语言", "Python is easy to learn.")
    print(f"添加的单词: {test_word}")
