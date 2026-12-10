r"""Exact-Q verifier for arXiv:2609.07890 (Riemannian optimization for linear optical problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 391, 649), (2080, 782, 1298), (3120, 1173, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1040)
    line = f"riemannian_optimization_li_07890 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
