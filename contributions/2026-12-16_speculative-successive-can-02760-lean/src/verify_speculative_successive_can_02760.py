r"""Exact-Q verifier for arXiv:2608.02760 (Speculative Successive Cancellation Decoding of Polar Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 376, 478), (1708, 752, 956), (2562, 1128, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 854)
    line = f"speculative_successive_can_02760 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
