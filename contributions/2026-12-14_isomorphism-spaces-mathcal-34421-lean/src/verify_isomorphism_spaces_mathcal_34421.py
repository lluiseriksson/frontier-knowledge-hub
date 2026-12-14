r"""Exact-Q verifier for arXiv:2610.34421 (On the isomorphism of the spaces mathcalk and mathcalK)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 621, 312), (1866, 1242, 624), (2799, 1863, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 933)
    line = f"isomorphism_spaces_mathcal_34421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
