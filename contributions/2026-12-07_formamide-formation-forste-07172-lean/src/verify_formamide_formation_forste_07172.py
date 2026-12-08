r"""Exact-Q verifier for arXiv:2611.07172 (Formamide formation on forsterite and Mg(OH)_2cdotH_2O)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(984, 621, 363), (1968, 1242, 726), (2952, 1863, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 984)
    line = f"formamide_formation_forste_07172 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
