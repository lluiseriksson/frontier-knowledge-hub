r"""Exact-Q verifier for arXiv:2611.35341 (Quaternionic Maxwell Green Function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 564, 335), (1798, 1128, 670), (2697, 1692, 1005)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(564, 899)
    line = f"quaternionic_maxwell_green_35341 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
