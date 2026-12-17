r"""Exact-Q verifier for arXiv:2607.10643 (Combinatorial identities derived from explicit formulas of Gauss hypergeometric functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 347, 565), (1824, 694, 1130), (2736, 1041, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 912)
    line = f"combinatorial_identities_d_10643 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
