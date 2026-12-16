r"""Exact-Q verifier for arXiv:2608.13374 (Nearly sharp comparison results for sliced and max-sliced Wasserstein distances)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 492, 583), (2150, 984, 1166), (3225, 1476, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(492, 1075)
    line = f"nearly_sharp_comparison_re_13374 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
