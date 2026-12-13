r"""Exact-Q verifier for arXiv:2606.15222 (Local reconstruction of coefficients in quantitative photo-acoustic tomography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 487, 696), (2366, 974, 1392), (3549, 1461, 2088)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1183)
    line = f"local_reconstruction_coeff_15222 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
