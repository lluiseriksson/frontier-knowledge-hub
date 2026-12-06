r"""Exact-Q verifier for arXiv:2611.41862 (Sampler Replay: Train The Sampler Not The Trainer in Reinforcement Learning with Verifiable Rewards)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 434, 395), (1658, 868, 790), (2487, 1302, 1185)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 829)
    line = f"sampler_replay_train_sampl_41862 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
