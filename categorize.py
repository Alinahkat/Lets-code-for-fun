# Team Categorizer - Simple program for the team
# Colleagues: Lethabo Manamela, Sarah Kekana, Katlego Modiba, Dithoriso Tlaka, Katlego Phasha, Kgaogelo Mohlatlole

colleagues = [
    "Lethabo Manamela",
    "Sarah Kekana",
    "Katlego Modiba",
    "Dithoriso Tlaka",
    "Katlego Phasha",
    "Kgaogelo Mohlatlole"
]

# Each person gets their own unique category name
categories = {
    "Lethabo Manamela":    "Category Alpha",
    "Sarah Kekana":        "Category Bravo",
    "Katlego Modiba":      "Category Charlie",
    "Dithoriso Tlaka":     "Category Delta",
    "Katlego Phasha":      "Category Echo",
    "Kgaogelo Mohlatlole": "Category Foxtrot"
}

def categorize_colleague():
    print("=====================================")
    print("      Welcome to Team Categorizer     ")
    print("=====================================")
    print("Enter your full name exactly as shown below:")
    print(" - Lethabo Manamela")
    print(" - Sarah Kekana")
    print(" - Katlego Modiba")
    print(" - Dithoriso Tlaka")
    print(" - Katlego Phasha")
    print(" - Kgaogelo Mohlatlole")
    print("-------------------------------------")
    
    name = input("\nEnter your name: ").strip()
    
    if name in categories:
        print("\n" + "="*40)
        print(f" Hello {name}! ")
        print(f" You belong to: {categories[name]}")
        print("="*40)
    else:
        print("\nSorry, that name is not in the team list.")
        print("Please check your spelling and try again.")
        print("Make sure to use the exact full name.")

# Run the program
if __name__ == "__main__":
    while True:
        categorize_colleague()
        
        again = input("\nWould you like to check another name? (yes/no): ").strip().lower()
        if again not in ['yes', 'y']:
            print("\nThank you! Goodbye 👋")
            break
        print("\n" + "-"*40 + "\n")
