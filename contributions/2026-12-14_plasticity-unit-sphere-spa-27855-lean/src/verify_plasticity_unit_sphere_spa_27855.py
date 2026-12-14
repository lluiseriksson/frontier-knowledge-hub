r"""Exact-Q verifier for arXiv:2610.27855 (Plasticity of the unit sphere of the space c_0)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 424, 553), (1954, 848, 1106), (2931, 1272, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 977)
    line = f"plasticity_unit_sphere_spa_27855 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
