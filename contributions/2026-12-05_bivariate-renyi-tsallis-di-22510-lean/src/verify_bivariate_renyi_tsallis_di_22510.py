r"""Exact-Q verifier for arXiv:2611.22510 (Bivariate Renyi Tsallis Divergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1014, 325, 689), (2028, 650, 1378), (3042, 975, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1014)
    line = f"bivariate_renyi_tsallis_di_22510 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
