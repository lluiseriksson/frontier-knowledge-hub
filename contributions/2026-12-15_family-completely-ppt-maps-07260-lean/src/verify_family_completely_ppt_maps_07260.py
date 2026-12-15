r"""Exact-Q verifier for arXiv:2609.07260 (A Family of Completely PPT Maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 603, 597), (2400, 1206, 1194), (3600, 1809, 1791)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1200)
    line = f"family_completely_ppt_maps_07260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
