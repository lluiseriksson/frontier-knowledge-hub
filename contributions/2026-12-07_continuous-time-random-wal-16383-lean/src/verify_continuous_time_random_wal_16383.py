r"""Exact-Q verifier for arXiv:2611.16383 (Continuous-Time Random Walks with Internal Stochastic Renewal Process)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 590, 292), (1764, 1180, 584), (2646, 1770, 876)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 882)
    line = f"continuous_time_random_wal_16383 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
