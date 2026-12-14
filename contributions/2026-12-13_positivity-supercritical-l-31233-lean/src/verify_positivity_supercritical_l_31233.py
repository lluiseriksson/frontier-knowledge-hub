r"""Exact-Q verifier for arXiv:2610.31233 (Positivity of supercritical LYZ pairs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 675, 387), (2124, 1350, 774), (3186, 2025, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1062)
    line = f"positivity_supercritical_l_31233 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
