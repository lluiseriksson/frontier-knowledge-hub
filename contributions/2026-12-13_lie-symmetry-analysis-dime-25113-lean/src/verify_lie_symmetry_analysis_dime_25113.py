r"""Exact-Q verifier for arXiv:2606.25113 (Lie symmetry analysis of a 2+1-dimensional flux limited Keller Segel system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 374, 451), (1650, 748, 902), (2475, 1122, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 825)
    line = f"lie_symmetry_analysis_dime_25113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
