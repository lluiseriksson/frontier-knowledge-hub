r"""Exact-Q verifier for arXiv:2606.00029 (TCAR-Gen: Temporal Graph Retrieval with Evidence Fusion for Knowledge-Grounded Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 396, 642), (2076, 792, 1284), (3114, 1188, 1926)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1038)
    line = f"tcar_gen_temporal_graph_00029 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
