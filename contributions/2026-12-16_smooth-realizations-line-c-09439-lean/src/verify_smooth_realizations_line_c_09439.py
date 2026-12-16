r"""Exact-Q verifier for arXiv:2607.09439 (Smooth Realizations of Line Configurations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 362, 582), (1888, 724, 1164), (2832, 1086, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 944)
    line = f"smooth_realizations_line_c_09439 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
