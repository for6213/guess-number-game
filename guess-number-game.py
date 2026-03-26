import random

def guess_number():
    secret_num = random.randint(1, 100)
    attempts = 0
    print("=== 猜数字游戏开始！===")
    print("我想了一个1-100之间的数字，你猜猜看？")
    
    while True:
        try:
            user_guess = int(input("请输入你猜的数字："))
            attempts += 1
            
            if user_guess < secret_num:
                print("太小了！再大一点~")
            elif user_guess > secret_num:
                print("太大了！再小一点~")
            else:
                print(f"恭喜你猜对了！答案就是 {secret_num}！")
                print(f"你一共猜了 {attempts} 次。")
                break
        except ValueError:
            print("请输入有效的数字哦！")

if __name__ == "__main__":
    guess_number()