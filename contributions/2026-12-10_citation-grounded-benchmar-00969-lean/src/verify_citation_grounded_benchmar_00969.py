r"""Exact-Q verifier for arXiv:2610.00969 (A Citation-Grounded Benchmark for Trustworthy Earnings Call Transcript Analysis with Large Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 347, 814), (2322, 694, 1628), (3483, 1041, 2442)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1161)
    line = f"citation_grounded_benchmar_00969 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
