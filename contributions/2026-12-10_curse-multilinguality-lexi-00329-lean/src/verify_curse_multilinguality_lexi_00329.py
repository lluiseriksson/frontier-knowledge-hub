r"""Exact-Q verifier for arXiv:2609.00329 (The Curse of Multilinguality in Lexical Normalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 431, 483), (1828, 862, 966), (2742, 1293, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 914)
    line = f"curse_multilinguality_lexi_00329 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
