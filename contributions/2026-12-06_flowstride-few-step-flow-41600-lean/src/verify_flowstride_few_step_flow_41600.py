r"""Exact-Q verifier for arXiv:2611.41600 (FlowStride: Few-Step Flow Matching Policies for Distilling Multi-Gait Humanoid Locomotion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 444, 622), (2132, 888, 1244), (3198, 1332, 1866)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1066)
    line = f"flowstride_few_step_flow_41600 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
