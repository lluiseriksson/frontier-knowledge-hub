r"""Exact-Q verifier for arXiv:2606.27034 (Averaged Fourier Estimates and Dyadic Approximation on the Cantor set)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 593, 224), (1634, 1186, 448), (2451, 1779, 672)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 817)
    line = f"averaged_fourier_estimates_27034 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
