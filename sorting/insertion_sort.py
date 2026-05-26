def insertion_sort(a):
    for i in range(1, len(a)):
        cur_val = a[i]
        cur_pos = i

        while cur_pos > 0 and a[cur_pos - 1] > cur_val:
            a[cur_pos] = a[cur_pos - 1]
            cur_pos -= 1

        a[cur_pos] = cur_val
    return a
A = [5, 3, 8, 4, 2]
print(insertion_sort(A))

#Solda sıralı kısma yeni eleman yerleştir