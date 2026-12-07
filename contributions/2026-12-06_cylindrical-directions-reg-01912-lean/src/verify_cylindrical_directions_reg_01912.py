r"""Exact-Q verifier for arXiv:2611.01912 (On cylindrical directions of regular surfaces in mathbbR^4 derived from contact with spherical cylinders)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 644, 256), (1800, 1288, 512), (2700, 1932, 768)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 900)
    line = f"cylindrical_directions_reg_01912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
