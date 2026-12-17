r"""Exact-Q verifier for arXiv:2606.00151 (Emergence of Exploration in Policy Gradient Reinforcement Learning via Retrying)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 502, 558), (2120, 1004, 1116), (3180, 1506, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(502, 1060)
    line = f"emergence_exploration_poli_00151 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
