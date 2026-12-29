def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))

    def count_days(cur):
        if cur > days:
            print("Harvest time!")
            return
        print(f"Day {cur}")
        count_days(cur + 1)

    count_days(1)
