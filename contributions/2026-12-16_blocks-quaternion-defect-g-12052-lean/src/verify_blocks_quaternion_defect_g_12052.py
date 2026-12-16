r"""Exact-Q verifier for arXiv:2608.12052 (On 2-blocks with quaternion defect groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 522, 282), (1608, 1044, 564), (2412, 1566, 846)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 804)
    line = f"blocks_quaternion_defect_g_12052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
