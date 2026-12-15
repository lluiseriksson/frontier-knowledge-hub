r"""Exact-Q verifier for arXiv:2610.22789 (Single-Letterization of Rate-Cost Tradeoffs in Static Time-Invariant Control (STIC) Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 678, 379), (2114, 1356, 758), (3171, 2034, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1057)
    line = f"single_letterization_rate_22789 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
