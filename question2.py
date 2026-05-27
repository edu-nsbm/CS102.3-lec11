# Develop a program to find the meximum number out of these numbers:


def main() -> None:
    marks_list: list[float] = []

    for count in range(1, 11):
        curr_mark: float = float(input(f"Enter mark {count}: "))
        marks_list.append(curr_mark)

    print(marks_list)

    curr_max: float = marks_list[0]

    for number in marks_list:
        if number > curr_max:
            curr_max = number

    print(f"{curr_max = }")


if __name__ == "__main__":
    main()
