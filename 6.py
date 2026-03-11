def is_lucky(num):
    s = str(num)

    sum1 = int(s[0]) + int(s[1]) + int(s[2])
    sum2 = int(s[3]) + int(s[4]) + int(s[5])

    if sum1 == sum2:
        return True
    else:
        return False


print(is_lucky(123420))
print(is_lucky(723422))