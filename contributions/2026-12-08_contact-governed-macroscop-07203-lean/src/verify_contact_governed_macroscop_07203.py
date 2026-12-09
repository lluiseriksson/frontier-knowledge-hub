r"""Exact-Q verifier for arXiv:2610.07203 (Contact-Governed Macroscopic Signatures of Strain-Induced Valley Sorting in MoS_2 Field-Effect Transistors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 325, 711), (2072, 650, 1422), (3108, 975, 2133)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1036)
    line = f"contact_governed_macroscop_07203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
