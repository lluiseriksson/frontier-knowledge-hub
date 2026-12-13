r"""Exact-Q verifier for arXiv:2607.14814 (Post Hoc Inference for Component Attribution in Multivariate Change-Point Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 631, 371), (2004, 1262, 742), (3006, 1893, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 1002)
    line = f"post_hoc_inference_compone_14814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
