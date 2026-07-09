import numpy as np


def input_scores():
    while True:
        try:
            count = int(input("请输入学生人数："))
            if count > 0:
                break
            print("学生人数必须大于0。")
        except ValueError:
            print("请输入整数。")

    names = []
    score_list = []

    for i in range(count):
        while True:
            name = input(f"请输入第{i + 1}个学生姓名：").strip()
            if name:
                break
            print("姓名不能为空。")

        while True:
            try:
                score = float(input("请输入成绩："))
                if 0 <= score <= 100:
                    break
                print("成绩应在0到100之间。")
            except ValueError:
                print("请输入正确的成绩。")

        names.append(name)
        score_list.append(score)

    print("成绩数据录入完成。")
    return names, np.array(score_list)


def show_statistics(names, scores):
    if len(scores) == 0:
        print("请先输入成绩数据。")
        return

    highest_index = np.argmax(scores)
    lowest_index = np.argmin(scores)
    pass_rate = np.sum(scores >= 60) / len(scores) * 100

    print(f"学生人数：{len(scores)}")
    print(f"平均成绩：{np.mean(scores):.2f}")
    print(f"最高成绩：{scores[highest_index]:g}（{names[highest_index]}）")
    print(f"最低成绩：{scores[lowest_index]:g}（{names[lowest_index]}）")
    print(f"及格率：{pass_rate:.2f}%")


def show_ranking(names, scores):
    if len(scores) == 0:
        print("请先输入成绩数据。")
        return

    order = np.argsort(scores)[::-1]
    print("成绩排名：")
    for rank, index in enumerate(order, start=1):
        print(f"第{rank}名：{names[index]}  {scores[index]:g}分")


def show_distribution(scores):
    if len(scores) == 0:
        print("请先输入成绩数据。")
        return

    excellent = np.sum(scores >= 90)
    good = np.sum((scores >= 80) & (scores < 90))
    medium = np.sum((scores >= 70) & (scores < 80))
    pass_count = np.sum((scores >= 60) & (scores < 70))
    fail = np.sum(scores < 60)

    print("成绩分布：")
    print(f"优秀（90-100）：{excellent}人")
    print(f"良好（80-89）：{good}人")
    print(f"中等（70-79）：{medium}人")
    print(f"及格（60-69）：{pass_count}人")
    print(f"不及格（0-59）：{fail}人")


def search_student(names, scores):
    if len(scores) == 0:
        print("请先输入成绩数据。")
        return

    name = input("请输入要查询的学生姓名：").strip()
    found = False

    for i in range(len(names)):
        if names[i] == name:
            score = scores[i]
            if score >= 90:
                level = "优秀"
            elif score >= 80:
                level = "良好"
            elif score >= 70:
                level = "中等"
            elif score >= 60:
                level = "及格"
            else:
                level = "不及格"

            print(f"姓名：{names[i]}")
            print(f"成绩：{score:g}")
            print(f"等级：{level}")
            found = True

    if not found:
        print("没有找到该学生。")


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
