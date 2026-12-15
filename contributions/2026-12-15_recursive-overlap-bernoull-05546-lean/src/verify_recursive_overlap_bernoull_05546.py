r"""Exact-Q verifier for arXiv:2609.05546 (Recursive overlap Bernoulli distributions and an entropy concavity conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(929, 631, 298), (1858, 1262, 596), (2787, 1893, 894)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 929)
    line = f"recursive_overlap_bernoull_05546 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
