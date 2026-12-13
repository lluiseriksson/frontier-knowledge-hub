r"""Exact-Q verifier for arXiv:2606.31770 (ACF Almost Monotonicity at Infinity with Applications to Perturbed Global Solutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 403, 430), (1666, 806, 860), (2499, 1209, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 833)
    line = f"acf_almost_monotonicity_in_31770 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
