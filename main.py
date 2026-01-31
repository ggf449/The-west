/******************************************************************************

Welcome to GDB Online.
  GDB online is an online compiler and debugger tool for C, C++, Python, PHP, Ruby, 
  C#, OCaml, VB, Perl, Swift, Prolog, Javascript, Pascal, COBOL, HTML, CSS, JS
  Code, Compile, Run and Debug online from anywhere in world.

*******************************************************************************/
#include <stdio.h>

int main()
{
    printf("Hello World");

    return 0;
}import random

def play_game():
    print("--- Python Target Practice ---")
    target_distance = random.randint(50, 150)
    print(f"Target spotted at {target_distance} yards.")
    
    try:
        # The problem: Calculate the perfect power level
        power = int(input("Enter power level (1-100): "))
        
        # Logic: We'll say each power point equals 1.5 yards
        shot_distance = power * 1.5
        
        print(f"Your shot traveled {shot_distance} yards...")
        
        # Problem-solving: Checking the outcome
        if shot_distance >= target_distance - 5 and shot_distance <= target_distance + 5:
            print("BULLSEYE! Perfect hit.")
        elif shot_distance < target_distance:
            print("TOO SHORT. The shot fell in the dirt.")
        else:
            print("TOO FAR. You overshot the target.")
            
    except ValueError:
        print("Invalid input! Please enter a number.")

play_game()
