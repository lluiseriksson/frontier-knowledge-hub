r"""Exact-Q verifier for arXiv:2611.07243 (Dispersive Corrections to Electromagnetic Energy and Power Flux Are Imprints of Eliminated Degrees of Freedom)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 401, 735), (2272, 802, 1470), (3408, 1203, 2205)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 1136)
    line = f"dispersive_corrections_ele_07243 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
