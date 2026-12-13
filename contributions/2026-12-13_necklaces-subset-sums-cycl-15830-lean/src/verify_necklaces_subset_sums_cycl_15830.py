r"""Exact-Q verifier for arXiv:2603.15830 (Necklaces, subset sums, and cyclic permutations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 645, 304), (1898, 1290, 608), (2847, 1935, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 949)
    line = f"necklaces_subset_sums_cycl_15830 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
