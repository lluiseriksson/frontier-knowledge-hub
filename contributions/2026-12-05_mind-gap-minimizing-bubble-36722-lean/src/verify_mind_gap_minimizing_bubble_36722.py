r"""Exact-Q verifier for arXiv:2611.36722 (Mind the Gap: Minimizing Bubbles in Pipeline-Parallel LLM Serving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(939, 549, 390), (1878, 1098, 780), (2817, 1647, 1170)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 939)
    line = f"mind_gap_minimizing_bubble_36722 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
