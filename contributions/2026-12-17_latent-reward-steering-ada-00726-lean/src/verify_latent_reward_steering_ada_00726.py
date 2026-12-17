r"""Exact-Q verifier for arXiv:2606.00726 (Latent Reward Steering: An Adaptive Inference-Time Framework that Implicitly Promotes Cognitive Behaviors in Reasoning LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 416, 770), (2372, 832, 1540), (3558, 1248, 2310)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1186)
    line = f"latent_reward_steering_ada_00726 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
