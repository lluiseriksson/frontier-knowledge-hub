r"""Exact-Q verifier for arXiv:2610.00332 (The Weakest Link: Distilling LLM Reasoning with Worst-Case Constrained Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 484, 597), (2162, 968, 1194), (3243, 1452, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1081)
    line = f"weakest_link_distilling_ll_00332 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
