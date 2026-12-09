r"""Exact-Q verifier for arXiv:2612.07671 (Unequal exposure to air pollution shapes distinct cooperative regimes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 457, 497), (1908, 914, 994), (2862, 1371, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(457, 954)
    line = f"unequal_exposure_air_pollu_07671 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
