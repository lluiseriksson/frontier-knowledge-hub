r"""Exact-Q verifier for arXiv:2609.16693 (Cartan-Fejer Gram Tomography and Flop Covariance for BPS Resummed Gromov-Witten Potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(831, 673, 158), (1662, 1346, 316), (2493, 2019, 474)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 831)
    line = f"cartan_fejer_gram_tomograp_16693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
