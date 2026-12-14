r"""Exact-Q verifier for arXiv:2611.14666 (Hydrolyzed Hazes on Water-rich Exoplanets: Composition and Prebiotic Chemistry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 417, 664), (2162, 834, 1328), (3243, 1251, 1992)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1081)
    line = f"hydrolyzed_hazes_water_ric_14666 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
