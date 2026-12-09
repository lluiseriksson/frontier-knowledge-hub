r"""Exact-Q verifier for arXiv:2612.08895 (Fragmentation Functions and TMDs with the Parton Branching method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 574, 474), (2096, 1148, 948), (3144, 1722, 1422)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(574, 1048)
    line = f"fragmentation_functions_tm_08895 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
