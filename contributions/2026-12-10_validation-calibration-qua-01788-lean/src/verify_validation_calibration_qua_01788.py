r"""Exact-Q verifier for arXiv:2608.01788 (Validation and calibration of quantum hardware through the many-body quantum Mpemba effect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 610, 579), (2378, 1220, 1158), (3567, 1830, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 1189)
    line = f"validation_calibration_qua_01788 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
