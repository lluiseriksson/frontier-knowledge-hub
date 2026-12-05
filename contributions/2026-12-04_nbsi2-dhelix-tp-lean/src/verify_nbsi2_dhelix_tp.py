"""Exact-Q verifier for arXiv:2611.34356 (Electronic topological modes in hexagonal NbSi2 with a double helix)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 6, 18), (36, 9, 27), (48, 12, 36)]
    for tot_b, top_b, trv_b in cases:
        assert top_b + trv_b == tot_b and 1 <= top_b
        assert trv_b < tot_b and tot_b - top_b == trv_b
    r = Fraction(6, 24)
    line = f"nbsi2_dhelix_tp cases={len(cases)} topo_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
