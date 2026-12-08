"""Zero-float exact-Q verifier for arXiv:2612.11515 (Normalized Magnetic Spectra & Trophic Incoherence)."""
from fractions import Fraction
import hashlib
import json

def trophic_f0(adj, h):
    num = Fraction(0)
    den = Fraction(0)
    n = len(adj)
    for i in range(n):
        for j in range(n):
            a = Fraction(adj[i][j])
            if a != 0:
                num += a * (h[j] - h[i] - Fraction(1)) ** 2
                den += a
    return num / den

def main():
    records = []
    # Layered 3-node DAG (hierarchical docs): exact F0 = 0 for h = [0, 1, 2]
    dag3 = [[0, 1, 0], [0, 0, 1], [0, 0, 0]]
    h_dag = [Fraction(0), Fraction(1), Fraction(2)]
    f_dag = trophic_f0(dag3, h_dag)
    assert f_dag == 0
    # Shift invariance h -> h + c
    assert trophic_f0(dag3, [x + Fraction(7, 3) for x in h_dag]) == f_dag
    records.append({"graph": "dag3", "f0": str(f_dag)})

    # 3-cycle directed graph: F0 > 0 for every h, exact minimum is F0 = 1 at uniform h
    cyc3 = [[0, 1, 0], [0, 0, 1], [1, 0, 0]]
    for h_vec in (
        [Fraction(0), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(1), Fraction(2)],
        [Fraction(1, 2), Fraction(3, 2), Fraction(1, 3)],
    ):
        f_cyc = trophic_f0(cyc3, h_vec)
        assert f_cyc >= Fraction(1)
        assert trophic_f0(cyc3, [x - Fraction(5, 2) for x in h_vec]) == f_cyc
        records.append({"graph": "cyc3", "f0": str(f_cyc)})

    # Symmetrized weight matrix W = 1/2 (A + A^T) symmetry & degree sum check
    A = [[0, 2, 1], [0, 0, 3], [1, 0, 0]]
    n = 3
    W = [[Fraction(A[i][j] + A[j][i], 2) for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in range(n):
            assert W[i][j] == W[j][i]
    deg = [sum(W[i]) for i in range(n)]
    assert sum(deg) == sum(Fraction(A[i][j]) for i in range(n) for j in range(n))
    records.append({"sym_total_deg": str(sum(deg))})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
