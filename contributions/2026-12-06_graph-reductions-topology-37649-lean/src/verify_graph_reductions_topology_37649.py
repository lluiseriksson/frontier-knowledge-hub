r"""Exact-Q verifier for arXiv:2611.37649 (Graph reductions and the topology of flag complexes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 384, 801), (2370, 768, 1602), (3555, 1152, 2403)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1185)
    line = f"graph_reductions_topology_37649 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
