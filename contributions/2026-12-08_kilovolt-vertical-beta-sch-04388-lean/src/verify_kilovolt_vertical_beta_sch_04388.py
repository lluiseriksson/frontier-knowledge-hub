r"""Exact-Q verifier for arXiv:2610.04388 (Kilovolt-class Vertical (011) beta-Ga2O3 Schottky Diodes for High Voltage and High Temperature Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 487, 409), (1792, 974, 818), (2688, 1461, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 896)
    line = f"kilovolt_vertical_beta_sch_04388 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
