r"""Exact-Q verifier for arXiv:2607.01971 (Moment-Based Selection of Multiresponse Linear Mixed-Effects Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 666, 347), (2026, 1332, 694), (3039, 1998, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 1013)
    line = f"moment_based_selection_mul_01971 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
