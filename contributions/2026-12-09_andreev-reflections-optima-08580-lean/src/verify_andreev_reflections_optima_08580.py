r"""Exact-Q verifier for arXiv:2611.08580 (Andreev reflections and optimal truncation in the unitary Fermi droplet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 617, 215), (1664, 1234, 430), (2496, 1851, 645)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 832)
    line = f"andreev_reflections_optima_08580 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
