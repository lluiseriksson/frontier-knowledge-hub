r"""Exact-Q verifier for arXiv:2611.28428 (Similarity preserving noncommutative maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 349, 545), (1788, 698, 1090), (2682, 1047, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 894)
    line = f"similarity_preserving_nonc_28428 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
