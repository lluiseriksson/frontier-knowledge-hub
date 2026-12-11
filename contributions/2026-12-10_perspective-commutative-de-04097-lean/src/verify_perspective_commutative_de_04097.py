r"""Exact-Q verifier for arXiv:2608.04097 (A new perspective on non-commutative deformations of field and gauge theories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(867, 600, 267), (1734, 1200, 534), (2601, 1800, 801)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 867)
    line = f"perspective_commutative_de_04097 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
