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
