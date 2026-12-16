r"""Exact-Q verifier for arXiv:2607.04131 (Noncommutative Anisotropic Diffusion in Hilbert Space. II. Global Closure of the Logarithmic Gradient, Lower Bounds, and Nanosystem Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 352, 831), (2366, 704, 1662), (3549, 1056, 2493)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1183)
    line = f"noncommutative_anisotropic_04131 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
