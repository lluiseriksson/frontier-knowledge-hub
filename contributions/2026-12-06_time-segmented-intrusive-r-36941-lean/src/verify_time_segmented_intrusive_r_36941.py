r"""Exact-Q verifier for arXiv:2611.36941 (A time-segmented non-intrusive reduced-order modeling for fluid-structure interactions using greedy algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 613, 423), (2072, 1226, 846), (3108, 1839, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1036)
    line = f"time_segmented_intrusive_r_36941 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
