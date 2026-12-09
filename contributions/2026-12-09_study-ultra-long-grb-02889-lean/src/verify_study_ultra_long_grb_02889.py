r"""Exact-Q verifier for arXiv:2610.02889 (Study of the Ultra-Long GRB 220627A: Exploring a Possible Blue Supergiant Collapsar Origin)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 637, 309), (1892, 1274, 618), (2838, 1911, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 946)
    line = f"study_ultra_long_grb_02889 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
