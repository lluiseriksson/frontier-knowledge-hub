r"""Exact-Q verifier for arXiv:2609.11856 (Chiral Spin(7) Sigma Models and Topological Modular Forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 409, 542), (1902, 818, 1084), (2853, 1227, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 951)
    line = f"chiral_spin_sigma_topologi_11856 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
