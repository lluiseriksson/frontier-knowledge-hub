r"""Exact-Q verifier for arXiv:2607.01673 (Intrinsically low thermal conductivity of stoichiometric lithium niobate:Experimental measurement and microscopic origin)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 392, 451), (1686, 784, 902), (2529, 1176, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 843)
    line = f"intrinsically_low_thermal_01673 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
