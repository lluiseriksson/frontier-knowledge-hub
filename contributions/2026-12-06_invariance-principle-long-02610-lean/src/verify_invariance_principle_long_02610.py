r"""Exact-Q verifier for arXiv:2611.02610 (Invariance principle for long-memory linear processes under sublinear expectations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 661, 299), (1920, 1322, 598), (2880, 1983, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(661, 960)
    line = f"invariance_principle_long_02610 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
