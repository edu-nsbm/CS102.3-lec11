# There is a list containing 10 numbers.
# When user asks for the index of a value, program must output it.


def main_s() -> None:
    nums: lis[int] = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

    print(f"{nums = }")

    requested_num: int = int(input("Ener number: "))

    index: int = -1

    for count in range(0, len(nums)):
        if nums[count] == requested_num:
            index = count

    if index == -1:
        print("Requested number not found in list")
    else:
        print(f"{index = }")


def main() -> None:
    nums: list[int] = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]

    print(f"{nums = }")

    requested_num: int = int(input("Enter number: "))

    if requested_num in nums:
        print(f"Index = {nums.index(requested_num)}")
    else:
        print("Requested number not found in list")


if __name__ == "__main__":
    main_s()
