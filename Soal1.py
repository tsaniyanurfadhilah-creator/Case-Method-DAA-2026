"""Soal 1: perbaikan interpolation search dan bukti eksekusi (indeks mulai dari 0)."""

P = [12, 19, 27, 33, 41, 48, 56, 62, 70, 77, 85, 93]
Q = [2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17, 2048]


def kode_awal(A, K, batas=1000):
    i, j = 0, len(A) - 1
    putaran = 0
    while i <= j:
        putaran += 1
        if putaran > batas:
            return "loop tidak berhenti"
        mid = i + (j - i) * (K - A[i]) // (A[j] - A[i])
        if A[mid] == K:
            return mid
        elif A[mid] < K:
            i = mid
        else:
            j = mid - 1
    return -1


def interpolation_search(A, K):
    i, j = 0, len(A) - 1
    while i <= j and A[i] <= K <= A[j]:
        if A[i] == A[j]:
            return i
        mid = i + (j - i) * (K - A[i]) // (A[j] - A[i])
        if A[mid] == K:
            return mid
        elif A[mid] < K:
            i = mid + 1
        else:
            j = mid - 1
    return -1


def coba(f, A, K):
    try:
        return f(A, K)
    except Exception as e:
        return type(e).__name__


if __name__ == "__main__":
    kasus = [("Q", Q, 6), ("[5, 5, 5]", [5, 5, 5], 5), ("P", P, 200),
             ("P", P, 12), ("P", P, 50), ("Q", Q, 7)]
    for nama, A, K in kasus:
        print(f"A={nama}, K={K}: awal={coba(kode_awal, A, K)}, "
              f"perbaikan={coba(interpolation_search, A, K)}")
    for A in (P, Q, [5, 5, 5], [7], []):
        for K in range(-50, 2100):
            h = interpolation_search(A, K)
            assert (h == -1 and K not in A) or A[h] == K
    print("Uji semua K dari -50 sampai 2099: lulus")
