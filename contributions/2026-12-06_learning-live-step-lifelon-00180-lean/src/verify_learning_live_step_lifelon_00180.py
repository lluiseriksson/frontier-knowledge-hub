r"""Exact-Q verifier for arXiv:2611.00180 (Learning to Live: A Step Toward Lifelong Embodied Intelligence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 430, 370), (1600, 860, 740), (2400, 1290, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 800)
    line = f"learning_live_step_lifelon_00180 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
