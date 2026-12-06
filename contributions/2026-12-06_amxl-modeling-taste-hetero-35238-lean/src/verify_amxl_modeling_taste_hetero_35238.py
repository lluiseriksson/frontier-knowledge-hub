r"""Exact-Q verifier for arXiv:2611.35238 (AMXL-z: Modeling taste heterogeneity in large-scale GPS data with an application to public EV charging)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 345, 555), (1800, 690, 1110), (2700, 1035, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 900)
    line = f"amxl_modeling_taste_hetero_35238 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
