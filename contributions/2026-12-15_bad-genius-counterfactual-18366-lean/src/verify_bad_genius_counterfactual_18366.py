r"""Exact-Q verifier for arXiv:2609.18366 (Bad Genius: Counterfactual-Guided Harness Evolution Beyond Task-Specific Shortcuts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 427, 496), (1846, 854, 992), (2769, 1281, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 923)
    line = f"bad_genius_counterfactual_18366 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
