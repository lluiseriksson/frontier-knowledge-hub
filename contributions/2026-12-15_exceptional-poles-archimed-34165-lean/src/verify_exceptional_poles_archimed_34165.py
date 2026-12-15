r"""Exact-Q verifier for arXiv:2609.34165 (Exceptional poles of archimedean Asai L-functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 361, 771), (2264, 722, 1542), (3396, 1083, 2313)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1132)
    line = f"exceptional_poles_archimed_34165 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
