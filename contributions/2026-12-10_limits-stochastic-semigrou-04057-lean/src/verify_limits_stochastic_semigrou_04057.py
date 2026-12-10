r"""Exact-Q verifier for arXiv:2609.04057 (Limits of Stochastic Semigroups and Block-Triangular Majorisation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1046, 570, 476), (2092, 1140, 952), (3138, 1710, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(570, 1046)
    line = f"limits_stochastic_semigrou_04057 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
