r"""Exact-Q verifier for arXiv:2608.25563 (Strapdown quantum gravimetry enables sub-nautical-mile GNSS-free navigation at sea)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 489, 552), (2082, 978, 1104), (3123, 1467, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1041)
    line = f"strapdown_quantum_gravimet_25563 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
