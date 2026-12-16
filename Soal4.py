"""Soal 4: MST dengan runut-balik pada 5 data center, dibandingkan dengan Kruskal milik tim.

Cara pakai: python3 soal4.py <folder repo tim>
"""
import os
import sys

repo = sys.argv[1] if len(sys.argv) > 1 else "data-center-connectivity"
sys.path.insert(0, os.path.join(repo, "src"))
from graph import Graph, load_graph  # noqa: E402  (kode tim)
from kruskal import kruskal      # noqa: E402  (kode tim)

SIMPUL = ["DC-A", "DC-B", "DC-C", "DC-D", "DC-E"]


def siklus(terpilih, u, v):
    """True bila u dan v sudah terhubung oleh sisi yang terpilih."""
    tumpukan, dilihat = [u], {u}
    while tumpukan:
        x = tumpukan.pop()
        for a, b, _ in terpilih:
            y = b if a == x else a if b == x else None
            if y and y not in dilihat:
                dilihat.add(y)
                tumpukan.append(y)
    return v in dilihat


def runut_balik(sisi, n):
    terbaik = {"biaya": float("inf"), "sisi": None}
    catatan = []

    def bangkitkan(k, terpilih, biaya, induk):
        for x in (1, 0):
            u, v, c = sisi[k]
            nomor = len(catatan) + 2          # akar = simpul 1
            baru = terpilih + [(u, v, c)] if x else terpilih
            b = round(biaya + c * x, 2)
            sisa = len(sisi) - k - 1
            if x and siklus(terpilih, u, v):
                ket = "mati: siklus"
            elif len(baru) + sisa < n - 1:
                ket = "mati: sisi tersisa kurang"
            elif len(baru) == n - 1 and b < terbaik["biaya"]:
                terbaik.update(biaya=b, sisi=baru)
                ket = "solusi"
            elif b + (n - 1 - len(baru)) * (sisi[k + 1][2] if sisa else 0) >= terbaik["biaya"]:
                ket = "mati: batas biaya"
            else:
                ket = "hidup"
            catatan.append((nomor, induk, k + 1, f"{u}-{v}", x, b, ket))
            if ket == "hidup":
                bangkitkan(k + 1, baru, b, nomor)

    bangkitkan(0, [], 0.0, 1)
    return terbaik, catatan


if __name__ == "__main__":
    asli = load_graph(os.path.join(repo, "data", "dataset.csv"))
    g = Graph()
    for v in SIMPUL:
        g.add_vertex(v)
    for u, v, c, l in asli.edges:
        if u in SIMPUL and v in SIMPUL:
            g.add_edge(u, v, c, l)
    sisi = sorted(((u, v, c) for u, v, c, _ in g.edges), key=lambda e: (e[2], e[0], e[1]))
    print("Sisi terurut:", sisi)

    terbaik, catatan = runut_balik(sisi, g.n)
    print("simpul induk aras sisi x biaya keterangan")
    for baris in catatan:
        print(*baris)
    print("Runut-balik:", terbaik, "| simpul dibangkitkan:", len(catatan) + 1)

    log = []
    mst, total, lengkap = kruskal(g, log)
    print("Kruskal tim:", [(u, v, c) for u, v, c, _ in mst], total, "| sisi diperiksa:", len(log))
    print(*log, sep="\n")
    assert abs(total - terbaik["biaya"]) < 1e-9
