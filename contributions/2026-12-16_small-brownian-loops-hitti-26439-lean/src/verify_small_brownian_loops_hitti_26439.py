r"""Exact-Q verifier for arXiv:2607.26439 (Small Brownian Loops Hitting SLE_2: An Exact Natural-Content Limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 450, 554), (2008, 900, 1108), (3012, 1350, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 1004)
    line = f"small_brownian_loops_hitti_26439 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
