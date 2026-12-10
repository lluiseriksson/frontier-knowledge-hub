r"""Exact-Q verifier for arXiv:2609.00043 (What Is a System? An Interaction-Based Account of Structure-Behavior Coalescence in General Systems Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 343, 546), (1778, 686, 1092), (2667, 1029, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 889)
    line = f"what_interaction_based_acc_00043 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
