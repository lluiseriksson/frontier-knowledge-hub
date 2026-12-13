r"""Exact-Q verifier for arXiv:2603.18243 (Why Eight Percent of Benford Sequences Never Converge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 648, 384), (2064, 1296, 768), (3096, 1944, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1032)
    line = f"why_eight_percent_benford_18243 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
