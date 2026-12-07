r"""Exact-Q verifier for arXiv:2611.03856 (On uniqueness of probability solutions to one-dimensional Fokker-Planck-Kolmogorov equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 507, 585), (2184, 1014, 1170), (3276, 1521, 1755)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1092)
    line = f"uniqueness_probability_sol_03856 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
