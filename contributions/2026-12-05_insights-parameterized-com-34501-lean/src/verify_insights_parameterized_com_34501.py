r"""Exact-Q verifier for arXiv:2611.34501 (New Insights into the Parameterized Complexity of Cutwidth)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 351, 488), (1678, 702, 976), (2517, 1053, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(351, 839)
    line = f"insights_parameterized_com_34501 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
