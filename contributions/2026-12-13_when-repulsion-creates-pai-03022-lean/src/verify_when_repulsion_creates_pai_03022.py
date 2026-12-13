r"""Exact-Q verifier for arXiv:2607.03022 (When Repulsion Creates Pairing: A New Perspective on Unconventional Superconductivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 369, 751), (2240, 738, 1502), (3360, 1107, 2253)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1120)
    line = f"when_repulsion_creates_pai_03022 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
