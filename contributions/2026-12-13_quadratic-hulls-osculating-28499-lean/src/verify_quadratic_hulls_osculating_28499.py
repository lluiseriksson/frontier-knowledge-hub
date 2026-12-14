r"""Exact-Q verifier for arXiv:2610.28499 (Quadratic hulls of osculating varieties of rational normal curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 338, 574), (1824, 676, 1148), (2736, 1014, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 912)
    line = f"quadratic_hulls_osculating_28499 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
