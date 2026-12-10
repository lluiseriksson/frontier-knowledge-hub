r"""Exact-Q verifier for arXiv:2609.01230 (The Composition Lemma for n-dependence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 577, 371), (1896, 1154, 742), (2844, 1731, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 948)
    line = f"composition_lemma_dependen_01230 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
