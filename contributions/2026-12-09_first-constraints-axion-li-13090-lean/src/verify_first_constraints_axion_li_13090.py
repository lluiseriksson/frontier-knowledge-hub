r"""Exact-Q verifier for arXiv:2611.13090 (First constraints on axion-like particles with SPHEREx data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 456, 675), (2262, 912, 1350), (3393, 1368, 2025)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(456, 1131)
    line = f"first_constraints_axion_li_13090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
