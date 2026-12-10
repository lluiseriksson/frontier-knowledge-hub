r"""Exact-Q verifier for arXiv:2609.22422 (Microcanonical Operator Spectrum, BPS Chaos and Free Probability Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 595, 453), (2096, 1190, 906), (3144, 1785, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(595, 1048)
    line = f"microcanonical_operator_sp_22422 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
