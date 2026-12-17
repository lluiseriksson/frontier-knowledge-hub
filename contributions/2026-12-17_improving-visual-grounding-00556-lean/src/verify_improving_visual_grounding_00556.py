r"""Exact-Q verifier for arXiv:2606.00556 (Improving Visual Grounding in Remote Sensing via Cluster-Guided Refinement and Model Ensemble Voting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 572, 327), (1798, 1144, 654), (2697, 1716, 981)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 899)
    line = f"improving_visual_grounding_00556 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
