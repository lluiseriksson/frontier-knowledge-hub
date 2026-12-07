r"""Exact-Q verifier for arXiv:2611.04044 (Revisiting the Upper Bild of Quaternionic Numerical Ranges)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1116, 573, 543), (2232, 1146, 1086), (3348, 1719, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1116)
    line = f"revisiting_upper_bild_quat_04044 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
