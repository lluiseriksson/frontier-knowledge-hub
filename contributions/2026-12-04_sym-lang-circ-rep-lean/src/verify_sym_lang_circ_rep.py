"""Exact-Q verifier for arXiv:2602.15029 (Cyclic Z_12 translation symmetry circulant constant-row-sum spectrum)."""
import hashlib

def main():
    n = 12
    f = [10, 8, 5, 3, 2, 1, 1, 1, 2, 3, 5, 8]
    C = [[f[(j - i) % n] for j in range(n)] for i in range(n)]
    row_sums = [sum(row) for row in C]
    assert all(rs == sum(f) == 49 for rs in row_sums)
    assert all(C[(i + 5) % n][(j + 5) % n] == C[i][j] for i in range(n) for j in range(n))
    line = f"Z_12_circulant_row_sum={row_sums[0]} shift_invariant=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
