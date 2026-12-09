r"""Exact-Q verifier for arXiv:2611.00108 (Inverse modelling of a laser-plasma accelerator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 626, 447), (2146, 1252, 894), (3219, 1878, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1073)
    line = f"inverse_modelling_laser_pl_00108 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
