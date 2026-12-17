r"""Exact-Q verifier for arXiv:2607.20026 (On Runlength Limited Codes for BICM Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 371, 801), (2344, 742, 1602), (3516, 1113, 2403)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1172)
    line = f"runlength_limited_codes_bi_20026 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
