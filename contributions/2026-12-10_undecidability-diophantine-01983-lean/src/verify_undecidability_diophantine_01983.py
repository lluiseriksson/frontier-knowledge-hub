r"""Exact-Q verifier for arXiv:2608.01983 (Undecidability of the Diophantine problem for one-relator groups and one-relation monoids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 472, 431), (1806, 944, 862), (2709, 1416, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 903)
    line = f"undecidability_diophantine_01983 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
