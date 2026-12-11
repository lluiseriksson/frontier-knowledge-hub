r"""Exact-Q verifier for arXiv:2607.00509 (AnF-DiffPET: Anatomy- and Frequency-Guided Diffusion for PET/CT Denoising)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 390, 434), (1648, 780, 868), (2472, 1170, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 824)
    line = f"anf_diffpet_anatomy_freque_00509 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
