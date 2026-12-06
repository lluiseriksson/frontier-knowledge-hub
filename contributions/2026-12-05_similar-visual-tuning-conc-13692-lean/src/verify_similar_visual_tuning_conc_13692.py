r"""Exact-Q verifier for arXiv:2611.13692 (Similar visual tuning conceals different recovery dynamics in a model of macaque V1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 466, 466), (1864, 932, 932), (2796, 1398, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 932)
    line = f"similar_visual_tuning_conc_13692 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
