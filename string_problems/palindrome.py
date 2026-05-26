from MyDeque import Deque  # kendi deque sınıfını kullanıyoruz

def is_palindrome(s):
    d = Deque()
    # Harfleri/değerleri deque'e ekle (büyük-küçük harf farkını kaldırmak için lower())
    for ch in s:
        if ch.isalnum():          # sadece harf/sayı olsun istiyorsak (boşluk, noktalama atlanır)
            d.add_rear(ch.lower())
    still_ok = True
    while d.size() > 1 and still_ok:
        first = d.remove_front()   # baştaki
        last = d.remove_rear()     # sondaki
        if first != last:
            still_ok = False
    return still_ok