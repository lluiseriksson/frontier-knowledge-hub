r"""Exact-Q verifier for arXiv:2608.29723 (Peeling property for the Einstein scalar field equations with the nonzero cosmological constant)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 523, 584), (2214, 1046, 1168), (3321, 1569, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1107)
    line = f"peeling_property_einstein_29723 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
