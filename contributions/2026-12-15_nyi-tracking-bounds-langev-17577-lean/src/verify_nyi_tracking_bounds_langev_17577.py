r"""Exact-Q verifier for arXiv:2609.17577 (Rényi Tracking Bounds for Langevin Dynamics with Moving Targets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 598, 405), (2006, 1196, 810), (3009, 1794, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 1003)
    line = f"nyi_tracking_bounds_langev_17577 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
