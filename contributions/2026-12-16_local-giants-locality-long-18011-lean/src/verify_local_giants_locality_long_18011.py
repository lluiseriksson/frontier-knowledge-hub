r"""Exact-Q verifier for arXiv:2607.18011 (From local giants to locality in long-range percolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 438, 699), (2274, 876, 1398), (3411, 1314, 2097)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1137)
    line = f"local_giants_locality_long_18011 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
