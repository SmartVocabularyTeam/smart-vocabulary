"""
数据持久化模块
负责数据的保存和加载
"""
import json
import os

class Database:
    @staticmethod
    def save_to_file(data, filename):
        """保存数据到文件"""
        try:
            os.makedirs(os.path.dirname(filename), exist_ok=True)
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            return True
        except Exception as e:
            print(f"保存文件失败: {e}")
            return False
    
    @staticmethod
    def load_from_file(filename):
        """从文件加载数据"""
        try:
            if os.path.exists(filename):
                with open(filename, 'r', encoding='utf-8') as f:
                    return json.load(f)
            return []
        except Exception as e:
            print(f"加载文件失败: {e}")
            return []
