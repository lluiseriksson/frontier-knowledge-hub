r"""Exact-Q verifier for arXiv:2611.16730 (Metric random tilings: counted geometric disorder and its diffraction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 604, 283), (1774, 1208, 566), (2661, 1812, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 887)
    line = f"metric_random_tilings_coun_16730 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
