#!/usr/bin/env python3
"""
智能单词本 - 主程序入口
"""
import os
import sys

# 添加模块路径
sys.path.append(os.path.join(os.path.dirname(__file__), 'modules'))
sys.path.append(os.path.join(os.path.dirname(__file__), 'gui'))

def main():
    """主函数"""
    print("=== 智能单词本 ===")
    print("正在启动应用程序...")
    
    # 这里将集成各个模块
    try:
        # 初始化单词管理器
        from modules.word_manager import WordManager
        word_manager = WordManager()
        print("单词管理器初始化成功")
        
        # 显示当前单词数量
        print(f"当前单词数量: {word_manager.get_word_count()}")
        
        # 测试添加单词功能
        test_word = word_manager.add_word("algorithm", "算法", "The search algorithm is efficient.")
        print(f"添加测试单词: {test_word['word']}")
        print(f"当前单词数量: {word_manager.get_word_count()}")
        
        print("应用程序启动完成")
        
    except Exception as e:
        print(f"启动失败: {e}")

if __name__ == "__main__":
    main()
