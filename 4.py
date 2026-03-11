def max_of_four(a, b, c, d):
    maximum = a
    
    if b > maximum:
        maximum = b
        
    if c > maximum:
        maximum = c
        
    if d > maximum:
        maximum = d
        
    return maximum


result = max_of_four(5, 12, 7, 3)
print(result)