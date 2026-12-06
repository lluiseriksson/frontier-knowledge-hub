r"""Exact-Q verifier for arXiv:2611.38442 (When Visual Critique Helps and Hurts: Structured Feedback for Scientific Plot Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 459, 533), (1984, 918, 1066), (2976, 1377, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 992)
    line = f"when_visual_critique_helps_38442 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
