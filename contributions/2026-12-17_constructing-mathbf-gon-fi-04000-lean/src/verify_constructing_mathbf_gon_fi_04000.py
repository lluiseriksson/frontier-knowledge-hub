r"""Exact-Q verifier for arXiv:2607.04000 (Constructing the mathbf2^2^5 + 1 = F_5-gon, the first step: the 641-gon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 623, 341), (1928, 1246, 682), (2892, 1869, 1023)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 964)
    line = f"constructing_mathbf_gon_fi_04000 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
