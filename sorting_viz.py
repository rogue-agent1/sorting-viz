#!/usr/bin/env python3
"""sorting_viz - Visualize sorting algorithms in the terminal."""
import sys, random, time, os

def render(arr, highlight=set(), width=60):
    mx = max(arr) or 1
    lines = []
    for i, v in enumerate(arr):
        bar = '█' * int(v / mx * width)
        color = '\033[32m' if i in highlight else '\033[0m'
        lines.append(f"{color}{v:4} {bar}\033[0m")
    return '\n'.join(lines)

def bubble_sort(arr, viz=True, delay=0.05):
    a = arr[:]
    for i in range(len(a)):
        for j in range(len(a)-i-1):
            if a[j] > a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]
            if viz:
                os.system('clear')
                print(f"Bubble Sort — step {i*len(a)+j}")
                print(render(a, {j, j+1}))
                time.sleep(delay)
    return a

def quick_sort(arr):
    if len(arr) <= 1: return arr
    pivot = arr[len(arr)//2]
    left = [x for x in arr if x < pivot]
    mid = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + mid + quick_sort(right)

def benchmark(arr):
    import time as t
    algos = {'bubble': lambda a: bubble_sort(a, False), 'quick': quick_sort, 'builtin': sorted}
    for name, fn in algos.items():
        start = t.time()
        fn(arr[:])
        elapsed = t.time() - start
        print(f"  {name:>10}: {elapsed*1000:.1f}ms")

def main():
    args = sys.argv[1:]
    n = int(args[0]) if args and args[0].isdigit() else 20
    if '--bench' in args:
        arr = [random.randint(1,1000) for _ in range(n)]
        benchmark(arr); return
    delay = float(args[args.index('-d')+1]) if '-d' in args else 0.05
    arr = [random.randint(1, 50) for _ in range(n)]
    bubble_sort(arr, True, delay)

if __name__ == '__main__': main()
