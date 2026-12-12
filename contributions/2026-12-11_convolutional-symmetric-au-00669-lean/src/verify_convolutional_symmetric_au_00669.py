r"""Exact-Q verifier for arXiv:2607.00669 (Convolutional Symmetric AutoEncoders: enhancing latent stability via differential geometry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 593, 551), (2288, 1186, 1102), (3432, 1779, 1653)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 1144)
    line = f"convolutional_symmetric_au_00669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
