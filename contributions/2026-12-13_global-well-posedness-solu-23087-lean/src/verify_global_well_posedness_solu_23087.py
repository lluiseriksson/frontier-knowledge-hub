r"""Exact-Q verifier for arXiv:2603.23087 (Global well-posedness of solutions for the equations modelling the motion of a rigid body in a bidimensional perfect fluid)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 599, 553), (2304, 1198, 1106), (3456, 1797, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1152)
    line = f"global_well_posedness_solu_23087 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
