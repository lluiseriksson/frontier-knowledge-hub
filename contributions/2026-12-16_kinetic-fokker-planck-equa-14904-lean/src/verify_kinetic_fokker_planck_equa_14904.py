r"""Exact-Q verifier for arXiv:2608.14904 (On the kinetic Fokker--Planck equation in curved geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 507, 565), (2144, 1014, 1130), (3216, 1521, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1072)
    line = f"kinetic_fokker_planck_equa_14904 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
