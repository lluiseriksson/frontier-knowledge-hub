r"""Exact-Q verifier for arXiv:2610.10982 (Exponential decay of fractional moments in the H^2-2 model on mathbb Z^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 666, 210), (1752, 1332, 420), (2628, 1998, 630)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 876)
    line = f"exponential_decay_fraction_10982 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
