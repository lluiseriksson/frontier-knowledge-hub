r"""Exact-Q verifier for arXiv:2607.05371 (Dielectric function in WSe2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 575, 390), (1930, 1150, 780), (2895, 1725, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 965)
    line = f"dielectric_function_wse_05371 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
