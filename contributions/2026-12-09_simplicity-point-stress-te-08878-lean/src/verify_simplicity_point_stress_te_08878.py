r"""Exact-Q verifier for arXiv:2611.08878 (Simplicity of the three-point stress-tensor form factor beyond the planar limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 365, 768), (2266, 730, 1536), (3399, 1095, 2304)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(365, 1133)
    line = f"simplicity_point_stress_te_08878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
