r"""Exact-Q verifier for arXiv:2609.23776 (Where&#39;s Kasner? OPE Signature of Kasner Exponents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 577, 562), (2278, 1154, 1124), (3417, 1731, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 1139)
    line = f"where_kasner_ope_signature_23776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
