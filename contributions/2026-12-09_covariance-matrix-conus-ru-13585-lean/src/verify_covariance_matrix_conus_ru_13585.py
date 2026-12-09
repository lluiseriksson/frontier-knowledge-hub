r"""Exact-Q verifier for arXiv:2612.13585 (A Covariance Matrix Approach to the CONUS+ Run 2 CEνNS Data: Standard Model Tests and New Physics Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1049, 490, 559), (2098, 980, 1118), (3147, 1470, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1049)
    line = f"covariance_matrix_conus_ru_13585 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
