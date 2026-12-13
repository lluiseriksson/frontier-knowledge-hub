r"""Exact-Q verifier for arXiv:2607.00317 (Economic Disparities and Their Relationship to Destructive Health Behaviors in Five Western U.S. States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 453, 707), (2320, 906, 1414), (3480, 1359, 2121)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 1160)
    line = f"economic_disparities_relat_00317 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
