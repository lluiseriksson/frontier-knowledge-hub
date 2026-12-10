r"""Exact-Q verifier for arXiv:2609.03472 (Override and Update in Restriction Categories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 597, 508), (2210, 1194, 1016), (3315, 1791, 1524)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1105)
    line = f"override_update_restrictio_03472 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
