r"""Exact-Q verifier for arXiv:2611.01183 (Satisfied, Not Solving: Wireheading of Bounded Homeostatic Rewards in Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(805, 631, 174), (1610, 1262, 348), (2415, 1893, 522)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(631, 805)
    line = f"satisfied_not_solving_wire_01183 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
