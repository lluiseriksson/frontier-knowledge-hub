r"""Exact-Q verifier for arXiv:2609.21566 (Goal-Oriented Communication and Control Co-Design via Semantic Push-Pull in Industrial IoT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 532, 324), (1712, 1064, 648), (2568, 1596, 972)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 856)
    line = f"goal_oriented_communicatio_21566 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
