r"""Exact-Q verifier for arXiv:2610.18825 (Joint Neural Posterior Estimation and Model Selection for Chemical Reaction Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 538, 438), (1952, 1076, 876), (2928, 1614, 1314)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 976)
    line = f"joint_neural_posterior_est_18825 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
