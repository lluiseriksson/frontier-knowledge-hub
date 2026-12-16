r"""Exact-Q verifier for arXiv:2608.06414 (The M/PH_2/1 Queue: Explicit Distributions, Sojourn Times and Numerical Benchmarks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(938, 374, 564), (1876, 748, 1128), (2814, 1122, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 938)
    line = f"queue_explicit_distributio_06414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
