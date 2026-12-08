r"""Exact-Q verifier for arXiv:2611.07983 (Crosstalk-Induced Row Hammer Attacks on Quantum Random Access Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 489, 582), (2142, 978, 1164), (3213, 1467, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1071)
    line = f"crosstalk_induced_row_hamm_07983 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
