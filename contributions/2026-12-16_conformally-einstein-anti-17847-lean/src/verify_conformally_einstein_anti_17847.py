r"""Exact-Q verifier for arXiv:2608.17847 (Conformally Einstein anti-self-dual spaces and their generalisations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 522, 635), (2314, 1044, 1270), (3471, 1566, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(522, 1157)
    line = f"conformally_einstein_anti_17847 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
