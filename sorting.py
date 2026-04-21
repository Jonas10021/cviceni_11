import random


def random_numbers(count, low=0, high=100):
    return [random.randint(low, high) for _ in range(count)]

def bubble_sort(numbers):
    seznam = list(numbers)
    n = len(seznam)

    for i in range(n):
        for j in range(n-1):
            if seznam[j] > seznam[j+1]:
                sezmam[j], seznam[j + 1] = seznam[1 + j], seznam[j]
        return seznam
def main():
   kratky = [5, 1, 4, 2, 8]
   print(bubble_sort(kratky))

if __name__ == '__main__':
        main()