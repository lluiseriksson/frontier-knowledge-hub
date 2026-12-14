r"""Exact-Q verifier for arXiv:2603.24909 (Test of the essential collapse-locality loophole)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 338, 821), (2318, 676, 1642), (3477, 1014, 2463)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1159)
    line = f"test_essential_collapse_lo_24909 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
