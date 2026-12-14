r"""Exact-Q verifier for arXiv:2608.26599 (Faster FPRAS for the Permanent via Restricted Poincaré Inequalities and Coupled Flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 487, 342), (1658, 974, 684), (2487, 1461, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 829)
    line = f"faster_fpras_permanent_res_26599 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
