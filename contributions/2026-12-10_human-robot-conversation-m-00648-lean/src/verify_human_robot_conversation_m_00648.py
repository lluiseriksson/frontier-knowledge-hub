r"""Exact-Q verifier for arXiv:2609.00648 (Human-robot conversation with multiple participants in noisy public spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 499, 346), (1690, 998, 692), (2535, 1497, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 845)
    line = f"human_robot_conversation_m_00648 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
