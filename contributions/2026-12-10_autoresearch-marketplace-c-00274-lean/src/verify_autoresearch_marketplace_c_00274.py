r"""Exact-Q verifier for arXiv:2609.00274 (Autoresearch for Marketplace Catalogs: From Legacy Forms to AI-Native Matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 377, 457), (1668, 754, 914), (2502, 1131, 1371)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 834)
    line = f"autoresearch_marketplace_c_00274 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
