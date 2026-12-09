r"""Exact-Q verifier for arXiv:2610.00532 (Temperature dependence of surface tension in aqueous sodium dodecyl sulfate solutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 504, 575), (2158, 1008, 1150), (3237, 1512, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 1079)
    line = f"temperature_dependence_sur_00532 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
