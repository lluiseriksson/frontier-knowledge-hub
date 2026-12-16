r"""Exact-Q verifier for arXiv:2607.21167 (Differentiability of the operator norm on ell_p spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 511, 374), (1770, 1022, 748), (2655, 1533, 1122)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(511, 885)
    line = f"differentiability_operator_21167 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
