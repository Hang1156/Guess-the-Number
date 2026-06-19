#!/usr/bin/env python3
"""猜数字游戏：电脑随机生成1-100的数字，用户输入猜测，提示大了或小了，猜对后显示尝试次数。"""

import random

def guess_number_game():
    # 生成1-100的随机数
    secret_number = random.randint(1, 100)
    attempts = 0
    
    print("欢迎来到猜数字游戏！")
    print("我已经想好了一个1到100之间的数字。")
    
    while True:
        try:
            # 获取用户输入
            guess = int(input("请输入你的猜测："))
            attempts += 1
            
            # 判断猜测结果
            if guess < secret_number:
                print("太小了！再试一次。")
            elif guess > secret_number:
                print("太大了！再试一次。")
            else:
                print(f"恭喜你，猜对了！数字就是 {secret_number}。")
                print(f"你总共尝试了 {attempts} 次。")
                break
                
        except ValueError:
            print("请输入有效的整数！")

if __name__ == "__main__":
    guess_number_game()
