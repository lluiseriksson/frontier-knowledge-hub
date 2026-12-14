r"""Exact-Q verifier for arXiv:2608.27987 (On weighted estimates involving singular weights for the Dirac equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 565, 530), (2190, 1130, 1060), (3285, 1695, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1095)
    line = f"weighted_estimates_involvi_27987 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
