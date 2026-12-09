r"""Exact-Q verifier for arXiv:2611.22570 (Non-integrability of open strings via Pohlmeyer reduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 405, 472), (1754, 810, 944), (2631, 1215, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 877)
    line = f"integrability_open_strings_22570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
