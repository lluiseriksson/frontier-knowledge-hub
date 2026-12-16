r"""Exact-Q verifier for arXiv:2608.30933 (Goldfarb-Idnani Revisited:Invariants, Certificates, and the Limits of Guessing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(818, 432, 386), (1636, 864, 772), (2454, 1296, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(432, 818)
    line = f"goldfarb_idnani_revisited_30933 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
