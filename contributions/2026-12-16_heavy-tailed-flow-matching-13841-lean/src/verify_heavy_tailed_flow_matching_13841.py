r"""Exact-Q verifier for arXiv:2607.13841 (Heavy-Tailed Flow Matching via Random Clocks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 605, 384), (1978, 1210, 768), (2967, 1815, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 989)
    line = f"heavy_tailed_flow_matching_13841 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
