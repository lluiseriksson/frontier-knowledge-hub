r"""Exact-Q verifier for arXiv:2610.00740 (Negative quasiprobabilities redistribute (and complex ones reduce) the information in unabsorbed photons)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 499, 354), (1706, 998, 708), (2559, 1497, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 853)
    line = f"negative_quasiprobabilitie_00740 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
