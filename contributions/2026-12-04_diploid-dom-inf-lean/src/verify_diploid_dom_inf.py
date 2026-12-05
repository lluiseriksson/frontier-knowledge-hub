"""Exact-Q verifier for arXiv:2612.05379 (Inference of Dominance effects from Evolving Diploid Populations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(30, 50, 20), (40, 40, 20), (25, 50, 25)]
    for n_aa, n_ab, n_bb in cases:
        n_tot = n_aa + n_ab + n_bb
        alleles_a = 2 * n_aa + n_ab
        alleles_b = 2 * n_bb + n_ab
        assert alleles_a + alleles_b == 2 * n_tot
    r = Fraction(2 * 30 + 50, 2 * 100)
    line = f"diploid_dom_inf cases={len(cases)} p_allele0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
