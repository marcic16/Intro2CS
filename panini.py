# First task
plan = ["shopping", "walking", "studying", "library", "dinner"]
print(plan[0])
print(plan[-1])
print(plan[1:4])
print(plan[::-1])
plan[1] = "swimming"
print(plan)
plan.extend(["cooking"])
plan.insert(0, "reading")
plan.remove("shopping")
new_plan = ["traveling", "hiking"]
plan =plan + new_plan
print(plan)

# second task
city =("Poznan", "Poland", "52.41", "16.93")
print(city[1], city[-1])
print(type(city))
town,country,latitude,longitude = city
print( town, country)
city_list = list(city)
city_list[1] = "germany"
city_update = tuple(city_list)
print(city_update)

# Third task
mine = {
    "pizza", "sushi", "tacos", "pierogi",
       "pasta"}
friend = {
    "pizza", "tacos", "ramen", "salad", "burgers"
    }
all_food = mine | friend
print(all_food)
samefood = mine & friend
print(samefood)
differentfoods = mine ^ friend
print(differentfoods)
myfoods = mine - friend
print(myfoods)

# Fourth task
words = {
    "hat":"gorro", "fire":"fuego", "water":"agua", "air":"aire"
}
print(words["hat"])
print(len(words))

words["earth"] = "tierra"
words["hat"] = "gorra"
print(words)

words.update({
    "river":"rio", "hill":"lomo"
})
print(words)

print(list(words.keys()))
print(list(words.values()))
print(list(words.items()))
