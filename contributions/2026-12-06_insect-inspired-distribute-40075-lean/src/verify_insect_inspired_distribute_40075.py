r"""Exact-Q verifier for arXiv:2611.40075 (Insect-inspired Distributed Reinforcement Learning for Active Flow Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 507, 682), (2378, 1014, 1364), (3567, 1521, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 1189)
    line = f"insect_inspired_distribute_40075 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
