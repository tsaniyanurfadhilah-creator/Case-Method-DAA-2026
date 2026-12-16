"""Soal 2: penugasan asisten dengan branch and bound (matriks tereduksi) dan program dinamis."""
import heapq
from functools import lru_cache
from itertools import combinations, permutations

INF = float("inf")
d2 = 1
ONGKOS = [[11 - d2, 9, 13, 9],
          [12, 2, 14, 12],
          [10, 12, d2 + 2, 5],
          [12, 3, 12, 13]]
N = 4


def reduksi(m):
    m, r = [b[:] for b in m], 0
    for i in range(N):
        k = min(m[i])
        if 0 < k < INF:
            m[i] = [x - k for x in m[i]]
            r += k
    for j in range(N):
        k = min(m[i][j] for i in range(N))
        if 0 < k < INF:
            r += k
            for i in range(N):
                m[i][j] -= k
    return m, r


def branch_and_bound():
    m, c = reduksi(ONGKOS)
    hidup, jumlah = [(c, 1, (), m)], 1
    while hidup:
        c, no, jalur, m = heapq.heappop(hidup)
        print(f"simpul-E {no}, kelas {jalur}, c = {c}")
        i = len(jalur)
        if i == N:
            return jalur, c, jumlah
        for j in range(N):
            if j + 1 in jalur:
                continue
            a = [b[:] for b in m]
            a[i] = [INF] * N
            for b in a:
                b[j] = INF
            a, r = reduksi(a)
            jumlah += 1
            cs = c + m[i][j] + r
            print(f"  simpul {jumlah}: {'abcd'[i]} -> {j + 1}, {c} + {m[i][j]} + {r} = {cs}")
            heapq.heappush(hidup, (cs, jumlah, jalur + (j + 1,), a))


@lru_cache(None)
def f(k, S):
    """Ongkos minimum asisten ke-k sampai terakhir untuk himpunan kelas S, beserta j*."""
    if not S:
        return 0, ()
    nilai = {j: ONGKOS[k - 1][j - 1] + f(k + 1, tuple(x for x in S if x != j))[0] for j in S}
    b = min(nilai.values())
    return b, tuple(j for j in S if nilai[j] == b)


if __name__ == "__main__":
    print("Branch and bound:", branch_and_bound())
    for k in range(N, 0, -1):
        for S in combinations(range(1, N + 1), N - k + 1):
            print(f"f({k}, {S}) = {f(k, S)[0]}, j* = {f(k, S)[1]}")
    print("Brute force:", min((sum(ONGKOS[i][p[i] - 1] for i in range(N)), p)
                              for p in permutations(range(1, N + 1))))
