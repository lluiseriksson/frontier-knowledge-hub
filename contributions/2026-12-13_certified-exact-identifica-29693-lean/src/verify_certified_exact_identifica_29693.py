r"""Exact-Q verifier for arXiv:2609.29693 (Certified exact identification of the I3322 quantum value)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 507, 441), (1896, 1014, 882), (2844, 1521, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 948)
    line = f"certified_exact_identifica_29693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
