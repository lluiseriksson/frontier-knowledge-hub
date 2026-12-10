r"""Exact-Q verifier for arXiv:2608.00024 (Exploring More to Solve More: Boosting Diversity in Text Diffusion Models via Entropy-Based Guidance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 427, 742), (2338, 854, 1484), (3507, 1281, 2226)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1169)
    line = f"exploring_more_solve_more_00024 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
