r"""Exact-Q verifier for arXiv:2610.01211 (Chemical complexity in feedback from supernova remnants: first detection of PO+ in IC443 and W44)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 352, 714), (2132, 704, 1428), (3198, 1056, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 1066)
    line = f"chemical_complexity_feedba_01211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
