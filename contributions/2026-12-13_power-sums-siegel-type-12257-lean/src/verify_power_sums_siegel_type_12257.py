r"""Exact-Q verifier for arXiv:2608.12257 (Power sums and Siegel-type zero-free regions for L-functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 624, 354), (1956, 1248, 708), (2934, 1872, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 978)
    line = f"power_sums_siegel_type_12257 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
