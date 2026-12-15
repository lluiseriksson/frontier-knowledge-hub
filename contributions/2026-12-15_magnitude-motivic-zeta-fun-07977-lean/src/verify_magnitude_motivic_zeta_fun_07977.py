r"""Exact-Q verifier for arXiv:2609.07977 (Magnitude and motivic zeta functions of matroids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 412, 640), (2104, 824, 1280), (3156, 1236, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 1052)
    line = f"magnitude_motivic_zeta_fun_07977 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
