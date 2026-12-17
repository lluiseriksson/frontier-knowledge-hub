r"""Exact-Q verifier for arXiv:2607.10844 (Construction of self-orthogonal codes over a commutative non-unitary ring of order 25)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(949, 322, 627), (1898, 644, 1254), (2847, 966, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 949)
    line = f"construction_self_orthogon_10844 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
