def birthdayCakeCandles(candles):
    # Write your code here
    max_val = candles[0]
    c = 0
    for i in range(len(candles)):
        if max_val < candles[i]:
            max_val = candles[i]
    for j in range(len(candles)):
        if max_val == candles[j]:
            c+=1
    return c

print(birthdayCakeCandles([4,4,1,3,4,5,5]))