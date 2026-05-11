import random
import time

def generate_sequence(length):
    sequence = []
    for _ in range(length):
        sequence.append(random.choice("qwertyuiopasdfghjklzxcvbnm1234567890"))
    return sequence

def show_sequence(sequence):
    print("Remeber this sequence:")
    print(" ".join(sequence))
    time.sleep(3)
    print("\n" * 50)

def get_player_input():
    return list(input("Enter the sequence: "))

def check_answer(player_input, correct_sequence):
    return player_input == correct_sequence

def play_game():
    sequence_length = 3
    score = 0

    while True:
        sequence = generate_sequence(sequence_length)
        show_sequence(sequence)
    
        player_input = get_player_input()
    
        if check_answer(player_input, sequence):
            print("Correct!")
            score += 1
            sequence_length += 1
        else:
            print("Wrong! Game Over!")
            break
    print("Your final score:", score)

play_game()

    
    

