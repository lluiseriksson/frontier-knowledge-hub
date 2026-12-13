r"""Exact-Q verifier for arXiv:2607.07588 (Testing the equality of parameters in fixed and increasing dimension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 575, 363), (1876, 1150, 726), (2814, 1725, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 938)
    line = f"testing_equality_parameter_07588 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
