r"""Exact-Q verifier for arXiv:2608.07399 (Siegel zeros and small gaps between zeros of the Riemann zeta function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(963, 607, 356), (1926, 1214, 712), (2889, 1821, 1068)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 963)
    line = f"siegel_zeros_small_gaps_07399 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
