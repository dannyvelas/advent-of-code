import heapq

m = {}
with open("input.txt") as f:
    for line in f:
        num = int(line.rstrip())
        if num in m:
            m[num] += 1
        else:
            m[num] = 1

h = [(-v, k) for k, v in m.items()]
heapq.heapify(h)

print("top3:")
product = 1
for i in range(3):
    negV, k = heapq.heappop(h)
    print(k)
    product *= k

print(f"product: {product}")
