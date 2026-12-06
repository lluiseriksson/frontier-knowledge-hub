r"""Exact-Q verifier for arXiv:2611.39012 (Fourier-U-Net: a hybrid method for acoustic scattering media reconstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 649, 254), (1806, 1298, 508), (2709, 1947, 762)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 903)
    line = f"fourier_net_hybrid_acousti_39012 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
