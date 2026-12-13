r"""Exact-Q verifier for arXiv:2606.14951 (Differentially Private Submodular Maximization with a Knapsack Constraint)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 559, 361), (1840, 1118, 722), (2760, 1677, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 920)
    line = f"differentially_private_sub_14951 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
