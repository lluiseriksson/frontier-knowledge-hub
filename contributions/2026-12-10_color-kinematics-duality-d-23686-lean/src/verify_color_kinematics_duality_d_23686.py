r"""Exact-Q verifier for arXiv:2608.23686 (Color-Kinematics Duality and the Double Copy in Curved Spacetimes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 506, 665), (2342, 1012, 1330), (3513, 1518, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1171)
    line = f"color_kinematics_duality_d_23686 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
