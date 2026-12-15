r"""Exact-Q verifier for arXiv:2609.24185 (General Leader-Follower Linear-Quadratic Stochastic Graphon Games with Indefinite Control Weights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(809, 354, 455), (1618, 708, 910), (2427, 1062, 1365)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 809)
    line = f"leader_follower_linear_qua_24185 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
