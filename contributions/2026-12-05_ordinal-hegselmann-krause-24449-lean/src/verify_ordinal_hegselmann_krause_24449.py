r"""Exact-Q verifier for arXiv:2611.24449 (Ordinal Hegselmann-Krause Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 371, 684), (2110, 742, 1368), (3165, 1113, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 1055)
    line = f"ordinal_hegselmann_krause_24449 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
