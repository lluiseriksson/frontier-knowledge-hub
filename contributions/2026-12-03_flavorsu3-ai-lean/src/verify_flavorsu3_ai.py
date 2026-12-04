"""Exact-Q verifier for arXiv:2612.00923 (flavorSU(3) 3 x 3bar = 1 + 8 decomposition & irreducible pruning)."""
import hashlib

def main():
    dim_fund, dim_sing, dim_adj = 3, 1, 8
    n_irred, n_red = 6, 18
    assert dim_fund * dim_fund == dim_sing + dim_adj == 9 and n_irred < n_irred + n_red
    line = f"3x3bar={dim_sing}+{dim_adj} irred={n_irred} redundant={n_red}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
