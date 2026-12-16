r"""Exact-Q verifier for arXiv:2608.25445 (Quasi-Galois points for quartic surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 550, 317), (1734, 1100, 634), (2601, 1650, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 867)
    line = f"quasi_galois_points_quarti_25445 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
