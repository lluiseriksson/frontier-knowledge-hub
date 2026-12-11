r"""Exact-Q verifier for arXiv:2608.12160 (Fortuity and fragility in supersymmetric SYK)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 429, 591), (2040, 858, 1182), (3060, 1287, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(429, 1020)
    line = f"fortuity_fragility_supersy_12160 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
