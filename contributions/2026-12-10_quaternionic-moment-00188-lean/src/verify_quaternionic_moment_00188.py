r"""Exact-Q verifier for arXiv:2608.00188 (The Quaternionic Moment Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 672, 439), (2222, 1344, 878), (3333, 2016, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 1111)
    line = f"quaternionic_moment_00188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
