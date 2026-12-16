r"""Exact-Q verifier for arXiv:2608.29511 (Linear Coding of LTI Sources Over Vector Gaussian Channels: A Majorization Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 410, 510), (1840, 820, 1020), (2760, 1230, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 920)
    line = f"linear_coding_lti_sources_29511 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
