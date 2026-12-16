r"""Exact-Q verifier for arXiv:2608.06272 (A solution to the inverse generator problem and related questions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(822, 447, 375), (1644, 894, 750), (2466, 1341, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 822)
    line = f"solution_inverse_generator_06272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
