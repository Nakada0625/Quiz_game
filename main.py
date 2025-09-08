def main():
    print("クイズゲームへようこそ！")

    print("問題：世界で一番人口多い国は中国である。")
    answer = input("○×で答えてください：")

    if answer == "×":
        print("正解！")
    else:
        print("残念、不正解")

if __name__ == "__main__":
    main()
