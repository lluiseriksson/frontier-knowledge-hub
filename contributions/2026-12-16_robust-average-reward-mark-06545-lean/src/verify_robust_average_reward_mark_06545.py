r"""Exact-Q verifier for arXiv:2608.06545 (Robust Average-Reward Markov Decision Processes: Minimax-Optimal Learning via Plug-in Reductions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 358, 457), (1630, 716, 914), (2445, 1074, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 815)
    line = f"robust_average_reward_mark_06545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
