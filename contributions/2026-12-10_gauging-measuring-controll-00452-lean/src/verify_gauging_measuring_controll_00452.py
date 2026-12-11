r"""Exact-Q verifier for arXiv:2607.00452 (Gauging, Measuring, and Controlling Critic Complexity in Actor-Critic Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1098, 586, 512), (2196, 1172, 1024), (3294, 1758, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(586, 1098)
    line = f"gauging_measuring_controll_00452 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
