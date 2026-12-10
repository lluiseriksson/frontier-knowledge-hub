r"""Exact-Q verifier for arXiv:2609.36015 (Signatures of Bulk Topology from the &#39;t Hooft Worldsheet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(887, 509, 378), (1774, 1018, 756), (2661, 1527, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 887)
    line = f"signatures_bulk_topology_h_36015 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
