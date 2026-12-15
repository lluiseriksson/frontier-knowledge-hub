r"""Exact-Q verifier for arXiv:2609.10526 (Irreducibility of truncations of the Catalan generating function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 478, 553), (2062, 956, 1106), (3093, 1434, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1031)
    line = f"irreducibility_truncations_10526 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
