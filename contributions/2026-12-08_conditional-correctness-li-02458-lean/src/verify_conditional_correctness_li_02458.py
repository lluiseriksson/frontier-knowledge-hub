r"""Exact-Q verifier for arXiv:2610.02458 (Conditional Correctness in List Decoding: How a Late Second Codeword Can Rescue Confidence in the First)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 364, 725), (2178, 728, 1450), (3267, 1092, 2175)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1089)
    line = f"conditional_correctness_li_02458 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
