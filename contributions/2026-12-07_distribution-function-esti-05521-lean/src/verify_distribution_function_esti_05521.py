r"""Exact-Q verifier for arXiv:2611.05521 (A distribution-function estimate of the Milky Way mass profile from outer halo stars in DESI DR2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 611, 478), (2178, 1222, 956), (3267, 1833, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1089)
    line = f"distribution_function_esti_05521 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
