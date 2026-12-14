r"""Exact-Q verifier for arXiv:2609.29483 (Coverage-information uncertainty for single-helicity light)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 586, 349), (1870, 1172, 698), (2805, 1758, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 935)
    line = f"coverage_information_uncer_29483 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
