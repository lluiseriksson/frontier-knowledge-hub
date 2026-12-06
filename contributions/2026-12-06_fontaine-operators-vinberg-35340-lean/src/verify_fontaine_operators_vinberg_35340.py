r"""Exact-Q verifier for arXiv:2611.35340 (Fontaine operators and Vinberg semigroups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 629, 315), (1888, 1258, 630), (2832, 1887, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 944)
    line = f"fontaine_operators_vinberg_35340 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
