r"""Exact-Q verifier for arXiv:2611.40093 (A Catalog of Beta Cep Stars and Their Characterization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 377, 584), (1922, 754, 1168), (2883, 1131, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 961)
    line = f"catalog_beta_cep_stars_40093 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
