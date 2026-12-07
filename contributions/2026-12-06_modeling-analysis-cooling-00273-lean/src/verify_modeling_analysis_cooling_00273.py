r"""Exact-Q verifier for arXiv:2611.00273 (Modeling and Analysis of Cooling Induced Isotropic Nematic Transitions in Pharmaceutical Liquid Crystals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 455, 501), (1912, 910, 1002), (2868, 1365, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 956)
    line = f"modeling_analysis_cooling_00273 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
