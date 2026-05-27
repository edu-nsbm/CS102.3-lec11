# Write a program to store marks of 10 students in a list.


def main() -> None:
    marks_list: list[float] = []

    for count in range(1, 11):
        curr_mark: float = float(input(f"Enter mark {count}: "))
        marks_list.append(curr_mark)

    print(marks_list)


if __name__ == "__main__":
    main()
