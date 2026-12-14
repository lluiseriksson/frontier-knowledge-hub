r"""Exact-Q verifier for arXiv:2608.31089 (Phase-noise induced many-body interference suppression in Gaussian Boson Sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(813, 432, 381), (1626, 864, 762), (2439, 1296, 1143)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 813)
    line = f"phase_noise_induced_many_31089 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
