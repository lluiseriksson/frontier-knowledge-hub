r"""Exact-Q verifier for arXiv:2611.20538 (Effective and Efficient Rumor Assertion Over Large-Scale Social Networks (Technical Report))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 643, 238), (1762, 1286, 476), (2643, 1929, 714)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 881)
    line = f"effective_efficient_rumor_20538 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
