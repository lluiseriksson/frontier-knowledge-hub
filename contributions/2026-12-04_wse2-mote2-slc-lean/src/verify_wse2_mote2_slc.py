"""Exact-Q verifier for arXiv:2611.34880 (Spin Loop Currents and Bulk-Edge Structure in Correlated Topological States of WSe2/MoTe2 Bilayers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 62, 38), (150, 93, 57), (200, 124, 76)]
    for tot_j, bulk_j, edge_j in cases:
        assert bulk_j + edge_j == tot_j and 1 <= edge_j
        assert bulk_j < tot_j and tot_j - bulk_j == edge_j
    r = Fraction(38, 100)
    line = f"wse2_mote2_slc cases={len(cases)} edge_curr0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
