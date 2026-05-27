# Develop the same program as question2.py to find the minimum


def main() -> None:
    marks_list: list[float] = []

    for count in range(1, 11):
        curr_mark: float = float(input(f"Enter mark {count}: "))
        marks_list.append(curr_mark)

    print(marks_list)

    curr_min: float = marks_list[0]

    for number in marks_list:
        if number < curr_min:
            curr_min = number

    print(f"{curr_min = }")


if __name__ == "__main__":
    main()
