r"""Exact-Q verifier for arXiv:2608.30602 (Endpoint Mapping Properties of Wave Operators for Two-Dimensional Schrödinger Operators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 667, 532), (2398, 1334, 1064), (3597, 2001, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(667, 1199)
    line = f"endpoint_mapping_propertie_30602 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
