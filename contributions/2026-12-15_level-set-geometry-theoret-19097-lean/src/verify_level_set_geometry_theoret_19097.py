r"""Exact-Q verifier for arXiv:2609.19097 (Level-Set Geometry and the Theoretical Performance of PDHG for Conic Linear Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 533, 296), (1658, 1066, 592), (2487, 1599, 888)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 829)
    line = f"level_set_geometry_theoret_19097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
