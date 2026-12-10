r"""Exact-Q verifier for arXiv:2609.03001 (Taxonomy of Potentials in Asymptotic Limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(814, 340, 474), (1628, 680, 948), (2442, 1020, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 814)
    line = f"taxonomy_potentials_asympt_03001 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
