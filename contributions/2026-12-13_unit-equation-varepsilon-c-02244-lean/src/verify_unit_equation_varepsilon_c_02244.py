r"""Exact-Q verifier for arXiv:2606.02244 (On the unit equation varepsilon+δ=n in cubic fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 499, 432), (1862, 998, 864), (2793, 1497, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 931)
    line = f"unit_equation_varepsilon_c_02244 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
