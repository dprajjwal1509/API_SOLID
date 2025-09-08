from executer import Executor

if __name__ == "__main__":
    runner = Executor()

    print("Choose Input Source:")
    print("1. API")
    print("2. CSV")
    input_choice = input("Enter choice (api/csv): ").strip().lower()

    print("\nChoose Output Format:")
    print("1. TXT")
    print("2. CSV")
    print("3. PDF")
    output_choice = input("Enter choice (txt/csv/pdf): ").strip().lower()

    if input_choice == "api":
        source = "https://pokeapi.co/api/v2/pokemon?limit=10"
    else:
        source = "top10_pokemon.csv"   # existing CSV file

    destination = f"output.{output_choice}"
    runner.run(input_choice, output_choice, source, destination)
