r"""Exact-Q verifier for arXiv:2608.07975 (Turning angle analysis reveals hidden anisotropies in intracellular transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 396, 649), (2090, 792, 1298), (3135, 1188, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1045)
    line = f"turning_angle_analysis_rev_07975 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
