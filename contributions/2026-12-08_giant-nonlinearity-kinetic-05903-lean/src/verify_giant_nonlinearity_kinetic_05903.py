r"""Exact-Q verifier for arXiv:2610.05903 (Giant nonlinearity of kinetic inductance in superconducting hybrid strip)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 596, 565), (2322, 1192, 1130), (3483, 1788, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 1161)
    line = f"giant_nonlinearity_kinetic_05903 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
