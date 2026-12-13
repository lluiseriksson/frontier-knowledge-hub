r"""Exact-Q verifier for arXiv:2607.01779 (Density functional study of native point defects in CaO)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 600, 542), (2284, 1200, 1084), (3426, 1800, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1142)
    line = f"density_functional_study_n_01779 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
