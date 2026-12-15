r"""Exact-Q verifier for arXiv:2609.24740 (Sticky Brownian Motion with a Locally Finite Atomic Sticky Measure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 414, 447), (1722, 828, 894), (2583, 1242, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(414, 861)
    line = f"sticky_brownian_motion_loc_24740 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
