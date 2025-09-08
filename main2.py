def main():
    print("クイズゲームへようこそ！")

    print("問題：世界で一番人口多い国は中国である。")
    answer = input("○×で答えてください：")

    if answer == "×":
        print("\n正解！")
    else:
        print("\n残念、不正解")

    print("解説：2023年にインドが中国を抜いて人口世界一になったんだ！")

if __name__ == "__main__":
    main()
