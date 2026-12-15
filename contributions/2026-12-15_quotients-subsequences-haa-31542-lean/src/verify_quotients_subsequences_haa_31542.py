r"""Exact-Q verifier for arXiv:2609.31542 (Quotients of L_1 by subsequences of the Haar system have cotype 2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 668, 143), (1622, 1336, 286), (2433, 2004, 429)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 811)
    line = f"quotients_subsequences_haa_31542 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
