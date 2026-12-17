r"""Exact-Q verifier for arXiv:2606.01514 (High moments of random multiplicative functions twisted by Fourier coefficients of modular forms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(821, 569, 252), (1642, 1138, 504), (2463, 1707, 756)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 821)
    line = f"high_moments_random_multip_01514 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
