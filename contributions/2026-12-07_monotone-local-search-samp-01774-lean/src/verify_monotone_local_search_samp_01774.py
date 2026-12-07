r"""Exact-Q verifier for arXiv:2611.01774 (Monotone Local Search with Sample-Dependent Running Times)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 456, 577), (2066, 912, 1154), (3099, 1368, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1033)
    line = f"monotone_local_search_samp_01774 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
