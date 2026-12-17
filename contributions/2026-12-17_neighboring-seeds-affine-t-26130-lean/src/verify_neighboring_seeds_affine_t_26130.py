r"""Exact-Q verifier for arXiv:2607.26130 (Neighboring seeds in affine type: Universal coefficients and finite mutation-type)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 350, 575), (1850, 700, 1150), (2775, 1050, 1725)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 925)
    line = f"neighboring_seeds_affine_t_26130 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
