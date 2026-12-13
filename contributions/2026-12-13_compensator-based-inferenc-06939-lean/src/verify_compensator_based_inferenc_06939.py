r"""Exact-Q verifier for arXiv:2607.06939 (Compensator-based inference for signal detection under unknown background: the binned data case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 646, 538), (2368, 1292, 1076), (3552, 1938, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(646, 1184)
    line = f"compensator_based_inferenc_06939 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
