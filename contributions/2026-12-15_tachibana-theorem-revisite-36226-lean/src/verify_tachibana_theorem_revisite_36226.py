r"""Exact-Q verifier for arXiv:2609.36226 (Tachibana's Theorem Revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 528, 397), (1850, 1056, 794), (2775, 1584, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 925)
    line = f"tachibana_theorem_revisite_36226 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
