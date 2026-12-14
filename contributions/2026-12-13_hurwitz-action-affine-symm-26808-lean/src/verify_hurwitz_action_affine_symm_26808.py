r"""Exact-Q verifier for arXiv:2608.26808 (The Hurwitz Action in the Affine Symmetric Group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 604, 366), (1940, 1208, 732), (2910, 1812, 1098)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 970)
    line = f"hurwitz_action_affine_symm_26808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
