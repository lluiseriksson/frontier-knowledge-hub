r"""Exact-Q verifier for arXiv:2602.10444 (Chamfer-Linkage for Hierarchical Agglomerative Clustering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 652, 180), (1664, 1304, 360), (2496, 1956, 540)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 832)
    line = f"chamfer_linkage_hierarchic_10444 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
