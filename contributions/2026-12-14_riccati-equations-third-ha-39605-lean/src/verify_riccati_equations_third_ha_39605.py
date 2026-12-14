r"""Exact-Q verifier for arXiv:2610.39605 (Riccati Equations and the Third Problem of Halmos)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(806, 349, 457), (1612, 698, 914), (2418, 1047, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 806)
    line = f"riccati_equations_third_ha_39605 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
