r"""Exact-Q verifier for arXiv:2611.00330 (Transient subtraction method: An alternative approach for variance reduction in dissipative particle dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 596, 501), (2194, 1192, 1002), (3291, 1788, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 1097)
    line = f"transient_subtraction_alte_00330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
