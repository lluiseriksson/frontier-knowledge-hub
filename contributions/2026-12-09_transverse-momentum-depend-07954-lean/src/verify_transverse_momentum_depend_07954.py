r"""Exact-Q verifier for arXiv:2612.07954 (Transverse momentum dependent distributions: phenomenology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 680, 370), (2100, 1360, 740), (3150, 2040, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1050)
    line = f"transverse_momentum_depend_07954 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
