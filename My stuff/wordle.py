import random
import ShreeUTILS

words = [
    "about", "beach", "chair", "dance", "earth", "happy", "heart", 
    "light", "peace", "plant", "smart", "water", "apple", "block", 
    "cloud", "glass", "house", "money", "phone", "table", "train", "wheel"
]

random_word = random.choice(words)
guesses = []

for attempt in range(6):
    ShreeUTILS.clear_terminal()  # Added () to execute the function
    
    # Print previous guesses
    for g in guesses:
        print(g)
        
    # Print remaining blank lines
    for _ in range(6 - len(guesses)):
        print("_ _ _ _ _")
        
    # Get user input
    guess = input("\nEnter a 5-letter word: ").lower().strip()
    
    # Basic validation
    if len(guess) != 5:
        continue  # Skips the rest of the loop if it's not 5 letters

    # Split both words into lists of letters
    secret_letters = list(random_word)
    guess_letters = list(guess)
    result = ["⬜"] * 5  # Default to gray/white tiles

    # Pass 1: Check for exact matches (Green)
    for i in range(5):
        if guess_letters[i] == secret_letters[i]:
            result[i] = "🟩"
            secret_letters[i] = None  # Mark as used
            guess_letters[i] = None

    # Pass 2: Check for misplaced letters (Yellow)
    for i in range(5):
        if guess_letters[i] is not None and guess_letters[i] in secret_letters:
            result[i] = "🟨"
            secret_letters[secret_letters.index(guess_letters[i])] = None

    # Save the formatted guess and its colored feedback
    spaced_guess = " ".join(guess.upper())
    spaced_result = "".join(result)
    guesses.append(f"{spaced_guess}  {spaced_result}")

    # Check for win condition
    if guess == random_word:
        ShreeUTILS.clear_terminal()
        for g in guesses:
            print(g)
        print(f"\nYou won! The word was {random_word.upper()}.")
        break
else:
    # Runs if the loop finishes all 6 attempts without hitting 'break'
    ShreeUTILS.clear_terminal()
    for g in guesses:
        print(g)
    print(f"\nOut of tries! The word was {random_word.upper()}.")
