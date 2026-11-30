
# while statementswords = 100
days =0 
while words< 1000:
    forgotten = words* .02
    words = words - forgotten
    words = words + 30

    days += 1

print(days, round(words,1))

# for _ in_ statements

prices = [1,2,3,23,24,25]
total = 0
expensive = 0
for price in prices:
    total += price
    if price > 20:
        expensive += 1
    print(prices)

print("total",total)