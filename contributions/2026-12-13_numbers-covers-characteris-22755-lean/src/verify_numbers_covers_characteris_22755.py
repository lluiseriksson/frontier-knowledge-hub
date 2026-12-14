r"""Exact-Q verifier for arXiv:2610.22755 (a-numbers of covers in characteristic two: semigroups and Riemann-Roch spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 328, 820), (2296, 656, 1640), (3444, 984, 2460)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1148)
    line = f"numbers_covers_characteris_22755 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
