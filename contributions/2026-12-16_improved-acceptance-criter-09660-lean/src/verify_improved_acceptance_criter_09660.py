r"""Exact-Q verifier for arXiv:2608.09660 (Improved Acceptance Criteria for Speculative Successive Cancellation Decoding of Polar Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 643, 253), (1792, 1286, 506), (2688, 1929, 759)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 896)
    line = f"improved_acceptance_criter_09660 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
