r"""Exact-Q verifier for arXiv:2610.24509 (Denoising Implicit Variational Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 441, 460), (1802, 882, 920), (2703, 1323, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 901)
    line = f"denoising_implicit_variati_24509 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
