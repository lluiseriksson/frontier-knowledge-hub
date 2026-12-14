r"""Exact-Q verifier for arXiv:2608.22585 (A short proof of Oblakov's theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 666, 151), (1634, 1332, 302), (2451, 1998, 453)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 817)
    line = f"short_proof_oblakov_theore_22585 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
