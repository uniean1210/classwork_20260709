import numpy as np


def input_scores():
    pass


def show_statistics(names, scores):
    pass


def show_ranking(names, scores):
    pass


def show_distribution(scores):
    pass


def search_student(names, scores):
    pass


def show_menu():
    print("\n============================")
    print("        成绩分析系统")
    print("============================")
    print("1. 输入成绩数据")
    print("2. 查看成绩统计")
    print("3. 查看成绩排名")
    print("4. 查看成绩分布")
    print("5. 查询学生成绩")
    print("6. 退出系统")


def main():
    names = []
    scores = np.array([])

    while True:
        show_menu()
        choice = input("请选择：")

        if choice == "1":
            names, scores = input_scores()
        elif choice == "2":
            show_statistics(names, scores)
        elif choice == "3":
            show_ranking(names, scores)
        elif choice == "4":
            show_distribution(scores)
        elif choice == "5":
            search_student(names, scores)
        elif choice == "6":
            print("已退出成绩分析系统。")
            break
        else:
            print("输入错误，请重新选择。")


if __name__ == "__main__":
    main()
