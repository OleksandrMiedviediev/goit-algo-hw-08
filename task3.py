import heapq
from typing import List, Tuple


def connect_cables_min_cost(cables: List[int]) -> Tuple[int, List[Tuple[int, int, int]]]:
    
    if not cables:
        return 0, []
    
    if len(cables) == 1:
        return 0, []
    
    heap = cables.copy()
    heapq.heapify(heap)
    
    total_cost = 0
    operations = []
    
    while len(heap) > 1:
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)
        
        cost = first + second
        total_cost += cost
        
        operations.append((first, second, cost))
        heapq.heappush(heap, cost)
    
    return total_cost, operations


def connect_cables_verbose(cables: List[int]) -> int:
    
    if not cables:
        return 0
    
    if len(cables) == 1:
        return 0
    
    heap = cables.copy()
    heapq.heapify(heap)
    
    total_cost = 0
    step = 1
    
    print(f"Початкові кабелі: {sorted(cables)}")
    print(f"Купа: {heap}")
    
    while len(heap) > 1:
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)
        cost = first + second
        total_cost += cost
        
        print(f"Крок {step}:")
        print(f"  З'єднуємо кабелі: {first} + {second} = {cost}")
        print(f"  Витрата на цьому кроці: {cost}")
        print(f"  Накопичена витрата: {total_cost}")
        
        heapq.heappush(heap, cost)
        print(f"  Купа після: {sorted(heap)}")
        step += 1
    
    print(f"Загальна вартість: {total_cost}")
    
    return total_cost


def connect_cables_greedy_explanation(cables: List[int]) -> None:
    print("Чому жадібний підхід є оптимальним?\n")
    
    example = [4, 3, 2, 6]
    print(f"Кабелі: {example}")
    
    print("Поганий порядок:")
    print("  6 + 4 = 10")
    print("  10 + 3 = 13")
    print("  13 + 2 = 15")
    print("  Всього: 10 + 13 + 15 = 38")
    
    print("Оптимальний порядок:")
    print("  2 + 3 = 5")
    print("  4 + 5 = 9")
    print("  6 + 9 = 15")
    print("  Всього: 5 + 9 + 15 = 29")


if __name__ == "__main__":
    
    print("Завдання: Об'єднання кабелів з мінімальною вартістю\n")
    
    print("Приклад 1:")
    cables1 = [4, 3, 2, 6]
    total_cost1, operations1 = connect_cables_min_cost(cables1)
    
    print(f"Кабелі: {cables1}")
    for i, (c1, c2, cost) in enumerate(operations1, 1):
        print(f"  {i}. З'єднуємо {c1} + {c2} = {cost}")
    print(f"Всього: {total_cost1}\n")
    
    print("Приклад 2:")
    cables2 = [5, 10, 40, 30, 28]
    connect_cables_verbose(cables2)
    
    print("Граничні випадки:")
    print(f"Порожний список: {connect_cables_min_cost([])[0]}")
    print(f"Один кабель [42]: {connect_cables_min_cost([42])[0]}")
    
    total, ops = connect_cables_min_cost([10, 20])
    print(f"Два кабелі [10, 20]: {ops[0][0]} + {ops[0][1]} = {ops[0][2]}, всього: {total}\n")
    
    print("Приклад 3: однакові кабелі")
    cables4 = [5, 5, 5, 5]
    total_cost4, operations4 = connect_cables_min_cost(cables4)
    
    print(f"Кабелі: {cables4}")
    for i, (c1, c2, cost) in enumerate(operations4, 1):
        print(f"  {i}. З'єднуємо {c1} + {c2} = {cost}")
    print(f"Всього: {total_cost4}\n")
    
    connect_cables_greedy_explanation([4, 3, 2, 6])
    
    print("Приклад 4:")
    cables5 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    total_cost5, _ = connect_cables_min_cost(cables5)
    print(f"Кабелі: {cables5}")
    print(f"Вартість: {total_cost5}")
