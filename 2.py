def show_odd(a, b):
    for i in range(a + 1, b):
        if i % 2 != 0:
            print(i)

show_odd(3, 10)