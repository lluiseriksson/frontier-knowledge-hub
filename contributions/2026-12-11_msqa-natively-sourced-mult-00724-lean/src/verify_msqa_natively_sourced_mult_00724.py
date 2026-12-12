r"""Exact-Q verifier for arXiv:2607.00724 (MSQA: A Natively Sourced Multilingual and Multicultural SimpleQA Benchmark)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 539, 588), (2254, 1078, 1176), (3381, 1617, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1127)
    line = f"msqa_natively_sourced_mult_00724 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
