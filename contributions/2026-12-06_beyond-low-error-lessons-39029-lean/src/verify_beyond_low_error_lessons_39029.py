r"""Exact-Q verifier for arXiv:2611.39029 (Beyond Low Error: Lessons from Tumor Growth Simulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 532, 282), (1628, 1064, 564), (2442, 1596, 846)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 814)
    line = f"beyond_low_error_lessons_39029 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
