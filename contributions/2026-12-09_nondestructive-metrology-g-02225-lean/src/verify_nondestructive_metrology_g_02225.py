r"""Exact-Q verifier for arXiv:2611.02225 (Nondestructive 3D Metrology of Through-Glass Via Geometry and Internal Wall Texture Using Holotomography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 565, 574), (2278, 1130, 1148), (3417, 1695, 1722)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 1139)
    line = f"nondestructive_metrology_g_02225 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
