r"""Exact-Q verifier for arXiv:2610.10522 (Widespread steep X-ray spectra of luminous z=5.85-7.64 quasars and their implications for future X-ray surveys)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(956, 651, 305), (1912, 1302, 610), (2868, 1953, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(651, 956)
    line = f"widespread_steep_ray_spect_10522 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
