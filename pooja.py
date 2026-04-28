import random
from datetime import datetime

def generate_random_numbers(count=5):
    numbers = [random.randint(1, 100) for _ in range(count)]
    return numbers

def save_to_file(numbers):
    filename = "random_numbers.txt"
    with open(filename, "a") as file:
        file.write(f"{datetime.now()} -> {numbers}\n")
    print("Random numbers saved to", filename)

def main():
    print("Random Number Generator")
    nums = generate_random_numbers()
    print("Generated:", nums)
    save_to_file(nums)

if __name__ == "__main__":
    main()