import heapq

m = {}
with open("input.txt") as f:
    for line in f:
        num = int(line.rstrip())
        if num in m:
            m[num] += 1
        else:
            m[num] = 1

h = []
for k, v in m.items():
    heapq.heappush(h, (-v, k))

print("top3:")
product = 1
for i in range(3):
    negV, k = heapq.heappop(h)
    print(k)
    product *= k

print(f"product: {product}")
