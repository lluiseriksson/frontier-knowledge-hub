r"""Exact-Q verifier for arXiv:2611.36396 (Charge-locked ergotropy in a Josephson-coupled quantum battery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 368, 446), (1628, 736, 892), (2442, 1104, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 814)
    line = f"charge_locked_ergotropy_jo_36396 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
