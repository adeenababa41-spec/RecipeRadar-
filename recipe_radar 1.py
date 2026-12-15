
import json

recipes = {
    "Pancakes": ["flour", "milk", "egg", "sugar"],
    "Omelette": ["egg", "salt", "oil"],
    "Fried Rice": ["rice", "egg", "vegetables", "oil", "salt"],
    "Tea": ["tea", "water", "milk", "sugar"],
    "Sandwich": ["bread", "butter", "cheese"]
}


try:
    file = open("recipes.json", "r")
    recipes = json.load(file)
    file.close()
except:
    pass


while True:
    print("\n=== RecipeRadar ===")
    print("1. Find Recipes")
    print("2. Add Recipe")
    print("3. Show Recipes")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        items = input("Enter ingredients you have: ")
        available = items.lower().split(",")

        for name in recipes:
            missing = []

            for ingredient in recipes[name]:
                if ingredient not in available:
                    missing.append(ingredient)

            if len(missing) == 0:
                print(name, "- You can make this recipe!")
            else:
                print(name, "- Missing:", ", ".join(missing))

    elif choice == "2":
        name = input("Enter recipe name: ")
        ingredients = input("Enter ingredients separated by commas: ")

        recipes[name] = ingredients.lower().split(",")

        file = open("recipes.json", "w")
        json.dump(recipes, file, indent=4)
        file.close()

        print("Recipe added successfully!")

    elif choice == "3":
        for name in recipes:
            print(name, ":", ", ".join(recipes[name]))

    elif choice == "4":
        print("Good luck cooking!")
        break

    else:
        print("Invalid choice. Try again.")
