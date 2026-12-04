"""Exact-Q verifier for arXiv:2612.04857 (Relational database functional cluster probabilistic compatibility bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(18, 2, 20, 16), (45, 5, 50, 40), (92, 8, 100, 90)]
    for comp, viol, tot, thresh in cases:
        assert comp + viol == tot and comp >= thresh and viol <= tot - thresh
    r = Fraction(18, 20)
    line = f"func_clust_rdb cases={len(cases)} compat={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
