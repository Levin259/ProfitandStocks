def calProfit(arr, arr_size):
    profit=0
    for i in range(1, arr_size):
        if arr[i]>=arr[i-1]:
            profit+=arr[i]-arr[i-1]
    return profit
prices=[678, 233, 1000, 1120, 50, 600, 690]
profit=calProfit(prices, len(prices))
print("Max Profit: ", profit)