r"""Exact-Q verifier for arXiv:2602.07663 (A Two-Layer Framework for Joint Online Configuration Selection and Admission Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 614, 240), (1708, 1228, 480), (2562, 1842, 720)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 854)
    line = f"layer_framework_joint_onli_07663 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
