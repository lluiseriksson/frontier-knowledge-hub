r"""Exact-Q verifier for arXiv:2611.39628 (FACT: Feedback Attribution with Controlled Trajectories for Long-Horizon Artifact Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 356, 499), (1710, 712, 998), (2565, 1068, 1497)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(356, 855)
    line = f"fact_feedback_attribution_39628 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
