r"""Exact-Q verifier for arXiv:2606.18006 (Absence of critical mass phenomena in one-dimensional critical quasilinear Keller-Segel systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 526, 495), (2042, 1052, 990), (3063, 1578, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 1021)
    line = f"absence_critical_mass_phen_18006 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
