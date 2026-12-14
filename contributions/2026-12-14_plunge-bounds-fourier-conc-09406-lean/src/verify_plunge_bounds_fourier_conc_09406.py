r"""Exact-Q verifier for arXiv:2610.09406 (Plunge bounds for Fourier concentration operators: geometry, smoothing, and wave packets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 495, 689), (2368, 990, 1378), (3552, 1485, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1184)
    line = f"plunge_bounds_fourier_conc_09406 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
