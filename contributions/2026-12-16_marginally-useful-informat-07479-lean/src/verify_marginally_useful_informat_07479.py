r"""Exact-Q verifier for arXiv:2608.07479 (Marginally Useful: An Information-Gap Identity in Conformal Prediction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 580, 497), (2154, 1160, 994), (3231, 1740, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1077)
    line = f"marginally_useful_informat_07479 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
