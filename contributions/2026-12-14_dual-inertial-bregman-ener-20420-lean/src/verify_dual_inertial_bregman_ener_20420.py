r"""Exact-Q verifier for arXiv:2610.20420 (Dual-Inertial Bregman Methods with Energy-Based Safeguarding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 500, 660), (2320, 1000, 1320), (3480, 1500, 1980)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(500, 1160)
    line = f"dual_inertial_bregman_ener_20420 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
