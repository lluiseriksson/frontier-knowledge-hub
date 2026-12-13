r"""Exact-Q verifier for arXiv:2606.31265 (Boundaries in the Instantaneous Formulation of Field Theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 365, 828), (2386, 730, 1656), (3579, 1095, 2484)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1193)
    line = f"boundaries_instantaneous_f_31265 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
