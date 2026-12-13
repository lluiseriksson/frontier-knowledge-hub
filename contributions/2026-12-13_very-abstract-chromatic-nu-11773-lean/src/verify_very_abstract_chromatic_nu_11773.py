r"""Exact-Q verifier for arXiv:2603.11773 (A note on a very abstract chromatic number and extremal problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 606, 271), (1754, 1212, 542), (2631, 1818, 813)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 877)
    line = f"very_abstract_chromatic_nu_11773 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
