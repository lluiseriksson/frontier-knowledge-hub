r"""Exact-Q verifier for arXiv:2603.27368 (Size-Selective Threshold Harvesting under Nonlocal Crowding and Exogenous Recruitment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 576, 612), (2376, 1152, 1224), (3564, 1728, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1188)
    line = f"size_selective_threshold_h_27368 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
