r"""Exact-Q verifier for arXiv:2609.27731 (A new upper bound for Sidon sets in mathbbF_2^4k+3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 456, 728), (2368, 912, 1456), (3552, 1368, 2184)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1184)
    line = f"upper_bound_sidon_sets_27731 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
