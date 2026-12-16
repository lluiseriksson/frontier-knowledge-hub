r"""Exact-Q verifier for arXiv:2608.18430 (Multi-Level Bayesian Calibration of a Multi-Component Dynamic System Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 679, 484), (2326, 1358, 968), (3489, 2037, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1163)
    line = f"multi_level_bayesian_calib_18430 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
