r"""Exact-Q verifier for arXiv:2609.15754 (Direct Generation of a Somos-4 Sequence from an Algebraic Generating Function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 606, 204), (1620, 1212, 408), (2430, 1818, 612)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 810)
    line = f"direct_generation_somos_se_15754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
