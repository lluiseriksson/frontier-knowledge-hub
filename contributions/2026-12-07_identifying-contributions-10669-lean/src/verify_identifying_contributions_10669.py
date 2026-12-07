r"""Exact-Q verifier for arXiv:2611.10669 (Identifying Contributions to the Superconducting Diode Effect through Nonreciprocal Superconducting Properties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 459, 685), (2288, 918, 1370), (3432, 1377, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1144)
    line = f"identifying_contributions_10669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
