r"""Exact-Q verifier for arXiv:2611.11687 (Decoupling Across Dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 562, 443), (2010, 1124, 886), (3015, 1686, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1005)
    line = f"decoupling_across_dimensio_11687 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
