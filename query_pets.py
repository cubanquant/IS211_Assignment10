import sqlite3

def main():
    conn = sqlite3.connect("pets.db")
    cursor = conn.cursor()

    while True:
        user_input = input("Enter a person ID (enter -1 to exit): ")

        if user_input == "-1":
            print("Exiting program.")
            break

        if not user_input.isdigit():
            print("Invalid input. Please enter a valid numeric ID.")
            continue

        person_id = int(user_input)

        cursor.execute(
            "SELECT first_name, last_name, age FROM person WHERE id = ?",
            (person_id,)
        )
        person = cursor.fetchone()

        if person is None:
            print("Error: Person not found.")
            continue

        first_name, last_name, age = person
        print(f"{first_name} {last_name}, {age} years old")

        cursor.execute("""
            SELECT pet.name, pet.breed, pet.age, pet.dead
            FROM pet
            JOIN person_pet ON pet.id = person_pet.pet_id
            WHERE person_pet.person_id = ?
        """, (person_id,))

        pets = cursor.fetchall()

        if not pets:
            print(f"{first_name} {last_name} does not own any pets.")
        else:
            for pet_name, breed, pet_age, dead in pets:
                status = "deceased" if dead == 1 else "alive"
                print(
                    f"{first_name} {last_name} owned {pet_name}, "
                    f"a {breed}, that was {pet_age} years old and is {status}."
                )

    conn.close()

if __name__ == "__main__":
    main()