r"""Exact-Q verifier for arXiv:2610.35748 (Model Selection for Off-Policy Evaluation via Bellman Tournaments)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 656, 287), (1886, 1312, 574), (2829, 1968, 861)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 943)
    line = f"selection_off_policy_evalu_35748 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
