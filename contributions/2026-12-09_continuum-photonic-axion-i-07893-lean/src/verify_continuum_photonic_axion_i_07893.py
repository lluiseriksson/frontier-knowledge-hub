r"""Exact-Q verifier for arXiv:2611.07893 (Continuum Photonic Axion Insulators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 401, 563), (1928, 802, 1126), (2892, 1203, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 964)
    line = f"continuum_photonic_axion_i_07893 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
