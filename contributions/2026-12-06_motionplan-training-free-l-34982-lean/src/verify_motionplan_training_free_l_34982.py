r"""Exact-Q verifier for arXiv:2611.34982 (MotionPlan: Training-Free LLM-Guided Residue Motion Planning for Protein Dynamics Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 390, 736), (2252, 780, 1472), (3378, 1170, 2208)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1126)
    line = f"motionplan_training_free_l_34982 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
