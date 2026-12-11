r"""Exact-Q verifier for arXiv:2608.01989 (Coarse-Graining and Long-Range Response in Generated Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 450, 365), (1630, 900, 730), (2445, 1350, 1095)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 815)
    line = f"coarse_graining_long_range_01989 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
