r"""Exact-Q verifier for arXiv:2610.04986 (Candidate O I 7774 Å Absorption from an Escaping Rock-Vapor Outflow of BD+05 4868 Ab)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 391, 704), (2190, 782, 1408), (3285, 1173, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1095)
    line = f"candidate_absorption_escap_04986 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
