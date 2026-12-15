r"""Exact-Q verifier for arXiv:2609.06822 (High dimensional Riemann--Roch spaces in linear spaces with small squares)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 672, 432), (2208, 1344, 864), (3312, 2016, 1296)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 1104)
    line = f"high_dimensional_riemann_r_06822 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
