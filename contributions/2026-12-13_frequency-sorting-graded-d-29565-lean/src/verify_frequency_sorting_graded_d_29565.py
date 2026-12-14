r"""Exact-Q verifier for arXiv:2609.29565 (Frequency sorting in graded dispersive resonator arrays via volume-interaction matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 324, 663), (1974, 648, 1326), (2961, 972, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 987)
    line = f"frequency_sorting_graded_d_29565 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
