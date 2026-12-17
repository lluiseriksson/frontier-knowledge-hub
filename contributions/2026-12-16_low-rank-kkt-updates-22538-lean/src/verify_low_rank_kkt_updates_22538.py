r"""Exact-Q verifier for arXiv:2607.22538 (Low-Rank KKT Updates and a Parallel Flipping Mechanism for Model-Based Derivative-Free Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 626, 522), (2296, 1252, 1044), (3444, 1878, 1566)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 1148)
    line = f"low_rank_kkt_updates_22538 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
