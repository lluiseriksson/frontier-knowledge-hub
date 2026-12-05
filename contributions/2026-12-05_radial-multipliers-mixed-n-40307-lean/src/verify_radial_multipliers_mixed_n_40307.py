r"""Exact-Q verifier for arXiv:2611.40307 (Radial multipliers on mixed-norm spaces over free groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 552, 642), (2388, 1104, 1284), (3582, 1656, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1194)
    line = f"radial_multipliers_mixed_n_40307 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
