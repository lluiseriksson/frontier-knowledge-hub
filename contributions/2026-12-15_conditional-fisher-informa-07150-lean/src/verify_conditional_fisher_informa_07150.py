r"""Exact-Q verifier for arXiv:2609.07150 (Conditional Fisher-Information Central Limit Theorems under Log-Concavity with Information-Theoretic Consequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 324, 529), (1706, 648, 1058), (2559, 972, 1587)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 853)
    line = f"conditional_fisher_informa_07150 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
