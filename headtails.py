import random

flip = [random.randint(0,1 ) for i in range(100)]
run = best = 1
for i in range(1, 100):
    run = run + 1 if flip[i] == flip[i-1] else 1
    best = max(best, run)

print(f"The Longest Streak: {best}")