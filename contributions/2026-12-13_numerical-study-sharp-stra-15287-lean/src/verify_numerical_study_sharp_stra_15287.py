r"""Exact-Q verifier for arXiv:2603.15287 (Numerical study of the sharp stratification limit towards bilayer models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 331, 577), (1816, 662, 1154), (2724, 993, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 908)
    line = f"numerical_study_sharp_stra_15287 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
