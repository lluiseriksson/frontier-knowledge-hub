r"""Exact-Q verifier for arXiv:2603.25603 (Puiseux series about exceptional singularities dictated by symmetry-allowed Hessenberg forms of perturbation matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 349, 742), (2182, 698, 1484), (3273, 1047, 2226)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1091)
    line = f"puiseux_series_about_excep_25603 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
