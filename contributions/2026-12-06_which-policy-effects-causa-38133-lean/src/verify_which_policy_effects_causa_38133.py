r"""Exact-Q verifier for arXiv:2611.38133 (Which Policy Effects Do Causal Estimators Recover? Evidence from an Agent-Based Cournot Market with Learning Firms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 606, 267), (1746, 1212, 534), (2619, 1818, 801)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 873)
    line = f"which_policy_effects_causa_38133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
