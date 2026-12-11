with open("input.txt") as f:
    sum = 0
    for file_line in f:
        line = file_line.strip()
        arr = list(line)
        start = 1
        lo, hi = 0, start
        while hi < len(arr):
            while hi < len(arr):
                if arr[lo] != arr[hi] and arr[lo] == "?":
                    arr[lo] = arr[hi]
                elif arr[lo] != arr[hi] and arr[hi] == "?":
                    arr[hi] = arr[lo]
                elif arr[lo] != arr[hi]:
                    break
                lo, hi = lo + 1, hi + 1
            if hi == len(arr):
                break
            # not equal and not question marks
            # reset array mutations
            arr = list(line)
            start += 1
            lo, hi = 0, start
        sum += start
    print(sum)
