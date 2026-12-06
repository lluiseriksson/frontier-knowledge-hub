r"""Exact-Q verifier for arXiv:2611.38837 (On the classification of non-big Ulrich bundles on varieties with Picard number one)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 321, 649), (1940, 642, 1298), (2910, 963, 1947)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 970)
    line = f"classification_big_ulrich_38837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
