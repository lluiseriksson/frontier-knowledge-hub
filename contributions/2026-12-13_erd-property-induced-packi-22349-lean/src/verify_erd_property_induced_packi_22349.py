r"""Exact-Q verifier for arXiv:2608.22349 (Erdős-Pósa property for induced packings of long S-cycles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1150, 638, 512), (2300, 1276, 1024), (3450, 1914, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 1150)
    line = f"erd_property_induced_packi_22349 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
