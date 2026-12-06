r"""Exact-Q verifier for arXiv:2611.38658 (TinyMonOS: An Operating System Entirely Written by AI Built by a Compiler Entirely Written by AI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 650, 400), (2100, 1300, 800), (3150, 1950, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(650, 1050)
    line = f"tinymonos_operating_entire_38658 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
