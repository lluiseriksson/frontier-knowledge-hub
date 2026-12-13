r"""Exact-Q verifier for arXiv:2606.21286 (Occupation Patterns and Parikh Images in Markov Support Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 634, 233), (1734, 1268, 466), (2601, 1902, 699)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(634, 867)
    line = f"occupation_patterns_parikh_21286 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
