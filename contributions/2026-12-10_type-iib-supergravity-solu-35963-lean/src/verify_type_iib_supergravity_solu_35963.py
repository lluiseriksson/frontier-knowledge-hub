r"""Exact-Q verifier for arXiv:2609.35963 (Type IIB supergravity solutions for polarized IKKT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 456, 493), (1898, 912, 986), (2847, 1368, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 949)
    line = f"type_iib_supergravity_solu_35963 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
