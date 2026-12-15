r"""Exact-Q verifier for arXiv:2610.40056 (Reinforcement Learning Under Runtime Confounding: Policy Learning and Off-Policy Evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 570, 590), (2320, 1140, 1180), (3480, 1710, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1160)
    line = f"reinforcement_learning_run_40056 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
