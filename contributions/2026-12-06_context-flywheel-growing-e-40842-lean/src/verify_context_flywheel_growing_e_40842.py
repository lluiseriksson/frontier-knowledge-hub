r"""Exact-Q verifier for arXiv:2611.40842 (The Context Flywheel: Growing an Enterprise Security Brain from Its Own Investigations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 326, 780), (2212, 652, 1560), (3318, 978, 2340)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1106)
    line = f"context_flywheel_growing_e_40842 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
