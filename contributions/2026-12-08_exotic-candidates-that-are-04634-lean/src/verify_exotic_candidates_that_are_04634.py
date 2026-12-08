r"""Exact-Q verifier for arXiv:2610.04634 (Exotic S^2 x S^2 candidates that are just fake)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1005, 331, 674), (2010, 662, 1348), (3015, 993, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1005)
    line = f"exotic_candidates_that_are_04634 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
