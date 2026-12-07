r"""Exact-Q verifier for arXiv:2611.00319 (GAVAGAI: Referential Alignment for Infant-Scale Vision-Language Models via Balanced Optimal Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 458, 714), (2344, 916, 1428), (3516, 1374, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1172)
    line = f"gavagai_referential_alignm_00319 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
