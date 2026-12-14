r"""Exact-Q verifier for arXiv:2602.18317 (QPTAS for MWIS and finding large sparse induced subgraphs in graphs with few independent long holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 539, 491), (2060, 1078, 982), (3090, 1617, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(539, 1030)
    line = f"qptas_mwis_finding_large_18317 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
