n = 10
a, b = 0, 1

print('Números Fibonacci:')
fibonacci_numbers = []

for _ in range(n):  
    fibonacci_numbers.append(str(a)) 
    a, b = b, a + b

print(' '.join(fibonacci_numbers))

# Se mostrarán los primeros 10 numeros de Fibonacci
# 0 1 1 2 3 5 8 13 21 34
