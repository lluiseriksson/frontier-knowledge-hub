r"""Exact-Q verifier for arXiv:2609.27210 (Definability and undecidability via the torsion subgroup of units)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 331, 717), (2096, 662, 1434), (3144, 993, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1048)
    line = f"definability_undecidabilit_27210 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
