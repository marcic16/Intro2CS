
# while statementswords = 100
days =0 
words = 100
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
print("average", sum(prices) / len(prices))


# for in and when statements

word = "python"
result = ""
for letter in word:
    result =letter +result
print(result) 

# plural machine 2
words = ["bus", "box", "city", "day", "cat", "buzz", "child", "mouse"]
irregulars = {"fox": "foxen", "child": "children", "goose": "geese", "man": "men", "woman": "women", "mouse": "mice"}

for word in words:
    if word in irregulars:
        plural = irregulars[word]
        print(irregulars[word])

    elif word[-1] == "x" or word[-1]== "z" or word[-1] == "s":
        plural = word + "es"
        print(word + "es")

    elif word[-1] == "y" and word[-2] not in "aeiou":
        plural = word[:-1] + "ies"
        print(word[:-1] + "ies")

    else:
        print(word + "s")

    
vowel = 0
for letter in word:
    if letter in word == "aeiou":
        vowel = vowel +1
print(word, plural, vowel)