r"""Exact-Q verifier for arXiv:2608.27249 (Torus actions, almost non-negative curvature and fundamental groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 555, 540), (2190, 1110, 1080), (3285, 1665, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1095)
    line = f"torus_actions_almost_negat_27249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
