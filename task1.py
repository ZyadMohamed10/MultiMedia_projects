barca_shirt = 275
barca_track = 375
pedri_boots = 700
total_budget = 2000
shoping_total = barca_shirt + barca_track + pedri_boots
if shoping_total <= total_budget:
    difference = total_budget - shoping_total 
    print("Shoping_total: ",shoping_total)
    print("You're below the budget \nYou have",difference, "left.")
else: difference = shoping_total - total_budget
print("Total budget: ",total_budget)
print("You're above the budget \nYou above budget by:",difference,"\nYou maybe need to put one item back")