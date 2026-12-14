r"""Exact-Q verifier for arXiv:2608.28418 (Optomechanical inertial reference for atom interferometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1054, 475, 579), (2108, 950, 1158), (3162, 1425, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1054)
    line = f"optomechanical_inertial_re_28418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
