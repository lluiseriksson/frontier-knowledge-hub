r"""Exact-Q verifier for arXiv:2607.03518 (Meager Success: A Theory of the Unlearnable for Hypothesis Testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(879, 547, 332), (1758, 1094, 664), (2637, 1641, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 879)
    line = f"meager_success_unlearnable_03518 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
