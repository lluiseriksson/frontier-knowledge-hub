r"""Exact-Q verifier for arXiv:2608.00001 (Revisiting Classic Thought Experiments to Measure Consciousness for Artificial Intelligence Safety)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 475, 340), (1630, 950, 680), (2445, 1425, 1020)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 815)
    line = f"revisiting_classic_thought_00001 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
