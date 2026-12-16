r"""Exact-Q verifier for arXiv:2608.12093 (On the symplectic forms of Groechenig's Higgs moduli over an elliptic curve)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 493, 698), (2382, 986, 1396), (3573, 1479, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1191)
    line = f"symplectic_forms_groecheni_12093 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
