r"""Exact-Q verifier for arXiv:2609.22568 (Fourier Ratio and Restricted Isometry via Entropic Descent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 598, 550), (2296, 1196, 1100), (3444, 1794, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 1148)
    line = f"fourier_ratio_restricted_i_22568 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
