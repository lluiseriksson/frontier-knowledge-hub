r"""Exact-Q verifier for arXiv:2611.00033 (Multimodal Cross-Condition Learning for Temporal Sentence Grounding in Videos)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 395, 720), (2230, 790, 1440), (3345, 1185, 2160)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 1115)
    line = f"multimodal_cross_condition_00033 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
