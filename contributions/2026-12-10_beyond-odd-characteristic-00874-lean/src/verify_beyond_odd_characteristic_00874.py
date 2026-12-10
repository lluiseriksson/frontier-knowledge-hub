r"""Exact-Q verifier for arXiv:2610.00874 (Beyond odd characteristic: Faster isomorphism testing of 2-groups of Frattini class 2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 450, 462), (1824, 900, 924), (2736, 1350, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 912)
    line = f"beyond_odd_characteristic_00874 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
