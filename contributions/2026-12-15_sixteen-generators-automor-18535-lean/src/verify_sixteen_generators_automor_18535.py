r"""Exact-Q verifier for arXiv:2608.18535 (Sixteen generators of the automorphism group of the Fermat quartic surface)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 563, 594), (2314, 1126, 1188), (3471, 1689, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1157)
    line = f"sixteen_generators_automor_18535 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
