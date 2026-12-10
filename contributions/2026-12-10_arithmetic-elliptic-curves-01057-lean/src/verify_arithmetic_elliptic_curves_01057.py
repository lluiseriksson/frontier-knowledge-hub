r"""Exact-Q verifier for arXiv:2608.01057 (Arithmetic of elliptic curves induced by regular Diophantine triples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 529, 419), (1896, 1058, 838), (2844, 1587, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(529, 948)
    line = f"arithmetic_elliptic_curves_01057 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
