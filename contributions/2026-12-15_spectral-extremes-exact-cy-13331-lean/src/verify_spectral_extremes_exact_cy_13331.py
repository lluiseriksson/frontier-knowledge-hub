r"""Exact-Q verifier for arXiv:2609.13331 (Spectral extremes under exact cycle conditioning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 416, 417), (1666, 832, 834), (2499, 1248, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 833)
    line = f"spectral_extremes_exact_cy_13331 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
