def challenge(arr,count,number):
    smaller = 0
    greater = 0
    equall = 0
    for element in arr:
        if element == number:
            equall+=1
        if element > number:
            greater+=1
        if element < number:
            smaller+=1
    return [smaller,equall,greater]

print(challenge([2,4,6,12,5,7,3],7,4))
                