# Simple recipe processing logic

def calculate_ingredients(servings):
    rice = 2 * servings
    chicken = 500 * servings
    return rice, chicken

def print_recipe():
    print("Basic Recipe Steps:")
    print("1. Prepare ingredients")
    print("2. Cook food")
    print("3. Serve hot")

def scale_recipe():
    servings = int(input("Enter number of servings: "))
    rice, chicken = calculate_ingredients(servings)
    
    print("For", servings, "servings you need:")
    print("Rice:", rice, "cups")
    print("Chicken:", chicken, "grams")

# Run program
if __name__ == "__main__":
    print_recipe()
    scale_recipe()