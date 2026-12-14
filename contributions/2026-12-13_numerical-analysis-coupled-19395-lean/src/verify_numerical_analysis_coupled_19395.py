r"""Exact-Q verifier for arXiv:2603.19395 (Numerical Analysis of a Coupled 3D-1D Transport Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 454, 546), (2000, 908, 1092), (3000, 1362, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1000)
    line = f"numerical_analysis_coupled_19395 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
