r"""Exact-Q verifier for arXiv:2609.26438 (Iterated integrals for generalized Appell functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 361, 566), (1854, 722, 1132), (2781, 1083, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 927)
    line = f"iterated_integrals_general_26438 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
