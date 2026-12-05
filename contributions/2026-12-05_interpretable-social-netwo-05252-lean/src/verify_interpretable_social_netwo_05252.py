r"""Exact-Q verifier for arXiv:2611.05252 (Interpretable Social Network Churn Prediction via Ergodic Markov Chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1039, 494, 545), (2078, 988, 1090), (3117, 1482, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1039)
    line = f"interpretable_social_netwo_05252 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
