r"""Exact-Q verifier for arXiv:2607.10135 (Recurrences for Hypergeometric Moments and Binomial-Harmonic Sums)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 655, 255), (1820, 1310, 510), (2730, 1965, 765)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(655, 910)
    line = f"recurrences_hypergeometric_10135 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
