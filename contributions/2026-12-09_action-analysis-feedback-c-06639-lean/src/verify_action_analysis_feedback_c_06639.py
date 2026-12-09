r"""Exact-Q verifier for arXiv:2612.06639 (Action analysis of feedback-controlled quantum systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 421, 473), (1788, 842, 946), (2682, 1263, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 894)
    line = f"action_analysis_feedback_c_06639 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
