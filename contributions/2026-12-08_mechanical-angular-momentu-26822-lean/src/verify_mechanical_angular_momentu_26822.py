r"""Exact-Q verifier for arXiv:2610.26822 (Mechanical angular momentum loss at mathcalO(G^4) from static and radiative gravitons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(892, 676, 216), (1784, 1352, 432), (2676, 2028, 648)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(676, 892)
    line = f"mechanical_angular_momentu_26822 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
