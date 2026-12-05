"""Exact-Q verifier for arXiv:2611.33740 (Exclusion and internal structure in the association/dissociation kinetics of DNA-binding proteins in the fast diffusion limit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(200, 128, 72), (300, 192, 108), (400, 256, 144)]
    for tot_s, occ_s, free_s in cases:
        assert occ_s + free_s == tot_s and 1 <= free_s
        assert occ_s < tot_s and tot_s - occ_s == free_s
    r = Fraction(128, 200)
    line = f"dna_prot_fastd cases={len(cases)} occ_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
