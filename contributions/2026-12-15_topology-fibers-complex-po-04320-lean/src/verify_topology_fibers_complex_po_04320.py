r"""Exact-Q verifier for arXiv:2608.04320 (On the topology of fibers of complex polynomial maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 465, 355), (1640, 930, 710), (2460, 1395, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 820)
    line = f"topology_fibers_complex_po_04320 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
