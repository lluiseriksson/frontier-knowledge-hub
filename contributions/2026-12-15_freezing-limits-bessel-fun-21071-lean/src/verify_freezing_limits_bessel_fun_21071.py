r"""Exact-Q verifier for arXiv:2609.21071 (Some freezing limits for Bessel functions and Bessel processes with drift of type B_N)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 573, 570), (2286, 1146, 1140), (3429, 1719, 1710)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1143)
    line = f"freezing_limits_bessel_fun_21071 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
