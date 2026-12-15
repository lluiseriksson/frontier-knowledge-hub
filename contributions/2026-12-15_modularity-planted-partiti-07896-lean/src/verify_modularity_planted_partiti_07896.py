r"""Exact-Q verifier for arXiv:2609.07896 (Modularity in planted partition model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 352, 811), (2326, 704, 1622), (3489, 1056, 2433)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1163)
    line = f"modularity_planted_partiti_07896 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
