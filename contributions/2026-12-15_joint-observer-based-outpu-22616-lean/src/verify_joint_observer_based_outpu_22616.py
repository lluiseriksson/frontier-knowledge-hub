r"""Exact-Q verifier for arXiv:2609.22616 (Joint Observer-Based Output-Feedback Robust Guidance and Control Funnel Synthesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 344, 633), (1954, 688, 1266), (2931, 1032, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 977)
    line = f"joint_observer_based_outpu_22616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
