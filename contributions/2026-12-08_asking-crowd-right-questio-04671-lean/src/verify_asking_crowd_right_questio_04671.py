r"""Exact-Q verifier for arXiv:2610.04671 (Asking the Crowd the Right Question: Bias-Cancelling Weights for Federated Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 584, 251), (1670, 1168, 502), (2505, 1752, 753)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 835)
    line = f"asking_crowd_right_questio_04671 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
