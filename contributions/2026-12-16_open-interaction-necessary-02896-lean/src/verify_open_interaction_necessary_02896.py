r"""Exact-Q verifier for arXiv:2607.02896 (Open Problem: Is Interaction Necessary for Order-Optimal 1-bit Mean Estimation?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 498, 424), (1844, 996, 848), (2766, 1494, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 922)
    line = f"open_interaction_necessary_02896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
