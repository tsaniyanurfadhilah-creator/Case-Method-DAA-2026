"""Soal 3: UCS dan A* untuk rute ambulan."""
d3 = 8
SISI = [("S", "A", 5), ("S", "B", 9), ("A", "C", 3), ("A", "D", 11), ("B", "D", 10),
        ("C", "E", 4), ("C", "T", 11), ("D", "E", 11), ("E", "T", 6)]
H = dict(S=12, A=10, B=15, C=8, D=14, E=5, T=0)


def graf(d3):
    g = {}
    for u, v, w in SISI + [("B", "T", 2 * d3 + 4)]:
        g.setdefault(u, {})[v] = w
        g.setdefault(v, {})[u] = w
    return g


def cari(g, awal, h, cetak=False):
    """h = semua nol berarti UCS. Mengembalikan (rute, waktu, simpul diekspansi)."""
    agenda, urut, ekspansi = [(h[awal], 0, awal, 0)], 0, 0
    while agenda:
        agenda.sort()
        f, _, jalur, biaya = agenda.pop(0)
        if jalur[-1] == "T":
            return jalur, biaya, ekspansi
        ekspansi += 1
        for n in sorted(g[jalur[-1]]):
            if n not in jalur:
                urut += 1
                b = biaya + g[jalur[-1]][n]
                agenda.append((b + h[n], urut, jalur + n, b))
        if cetak:
            print(f"  E: {jalur} g={biaya} f={f} | hidup:",
                  ", ".join(f"{j} g={b} f={x}" for x, _, j, b in sorted(agenda)))


if __name__ == "__main__":
    g, nol = graf(d3), dict.fromkeys(H, 0)
    print("UCS")
    print(cari(g, "S", nol, True))
    print("A*")
    print(cari(g, "S", H, True))
    print("A* dengan h(B) = 4:", cari(g, "S", {**H, "B": 4}))
    print("h* :", {n: cari(g, n, nol)[1] for n in H})
    print("h*(B) untuk d3 = 0..9:", [cari(graf(d), "B", nol)[1] for d in range(10)])
    for d in range(10):
        hs = {n: cari(graf(d), n, nol)[1] for n in H}
        assert all({**H, "B": 4}[n] <= hs[n] for n in H)
