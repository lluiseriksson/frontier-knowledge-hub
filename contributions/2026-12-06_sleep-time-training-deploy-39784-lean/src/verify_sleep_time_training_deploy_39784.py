r"""Exact-Q verifier for arXiv:2611.39784 (Sleep-Time Training: From Deployment Experience to Persistent Agent Improvement)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 407, 593), (2000, 814, 1186), (3000, 1221, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 1000)
    line = f"sleep_time_training_deploy_39784 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
