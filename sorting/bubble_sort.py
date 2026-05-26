def bubble_sort(a):
    n = len(a)
    for i in range(n - 1, 0, -1):  # sondan 1'e kadar
        for j in range(i):         # 0'dan i-1'e kadar
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
    return a

A = [5, 3, 8, 4, 2]
print(bubble_sort(A))

#sırayla büyüğü sonrakiyle değiştirerek en sona at