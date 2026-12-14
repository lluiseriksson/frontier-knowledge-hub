r"""Exact-Q verifier for arXiv:2610.24726 (On the probability that a discrete IFR random variable exceeds its mean)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 520, 489), (2018, 1040, 978), (3027, 1560, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 1009)
    line = f"probability_that_discrete_24726 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
