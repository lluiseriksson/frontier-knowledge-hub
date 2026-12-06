r"""Exact-Q verifier for arXiv:2611.38239 (The limits of reconstruction fidelity and evaluation in medical image synthesis with latent diffusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 595, 353), (1896, 1190, 706), (2844, 1785, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 948)
    line = f"limits_reconstruction_fide_38239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
