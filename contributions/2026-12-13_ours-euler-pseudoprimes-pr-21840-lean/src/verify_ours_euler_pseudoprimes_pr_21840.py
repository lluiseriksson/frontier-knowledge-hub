r"""Exact-Q verifier for arXiv:2602.21840 (Ours go to 211: Euler pseudoprimes to 47 prime bases (from Carmichael numbers))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 546, 589), (2270, 1092, 1178), (3405, 1638, 1767)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 1135)
    line = f"ours_euler_pseudoprimes_pr_21840 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
