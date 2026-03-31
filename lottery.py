print('Hello, welcome to this lottery probability calculator!\n'
      'This tool calculates:\n'
      '1) The theoretical probability of winning a lottery\n'
      '2) The practical probability (how many attempts are needed to win)\n'
      '3) The time required for the code to "win" the lottery')

import random
import time
import math

n = int(input('How many numbers are in the lottery? '))

total_combinations = math.comb(10, n)
theoretical_prob = 1.0 / total_combinations

attempts = 0
winning_sequence = []

# generate winning sequence
for i in range(n):
    num = random.randint(0, 9)
    winning_sequence.append(num)

start_time = time.time()

# simulation
while True:
    sequence = []
    attempts += 1

    for i in range(n):
        num = random.randint(0, 9)
        sequence.append(num)

    if sorted(sequence) == sorted(winning_sequence):
        break

end_time = time.time()

print('Winning sequence:', winning_sequence)
print('Attempts needed:', attempts)
print('Time required:', round(end_time - start_time, 6), 'seconds')
print('Theoretical probability:', theoretical_prob)

        
    
    

