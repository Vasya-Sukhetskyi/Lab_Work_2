sequence = [2, 3, 7, 2, 1, 0, 5, 2, 3, 1, 8, 4, 8]
A = 10

print("Вхідні дані:", sequence)
print("Шукаємо суму A =", A)
print("-" * 20)
print("Знайдені підрядки:")

max_len = 0 

for i in range(len(sequence)):
    current_sum = 0
    for j in range(i, len(sequence)):
        current_sum += sequence[j]
        
        if current_sum == A:
            subarray = sequence[i : j+1]
            
            print(*subarray, sep=", ")
            
            if len(subarray) > max_len:
                max_len = len(subarray)
        
        if current_sum > A:
             break

print("-" * 20)
print(f"Максимальна кількість елементів: {max_len}")