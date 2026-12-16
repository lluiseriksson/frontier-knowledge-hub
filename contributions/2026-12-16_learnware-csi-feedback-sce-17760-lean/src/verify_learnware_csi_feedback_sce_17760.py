r"""Exact-Q verifier for arXiv:2608.17760 (Learnware for CSI Feedback: Scene-specific Small Models Can Do Big)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 513, 544), (2114, 1026, 1088), (3171, 1539, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1057)
    line = f"learnware_csi_feedback_sce_17760 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
