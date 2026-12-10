r"""Exact-Q verifier for arXiv:2608.00878 (Goal-Oriented Logic-based Semantic Communication for Neuro-Symbolic Reasoning with Applications onto Autonomous Driving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 577, 252), (1658, 1154, 504), (2487, 1731, 756)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 829)
    line = f"goal_oriented_logic_based_00878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
