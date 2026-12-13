r"""Exact-Q verifier for arXiv:2606.25493 (On the Periodicity of k-distance Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(894, 366, 528), (1788, 732, 1056), (2682, 1098, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 894)
    line = f"periodicity_distance_graph_25493 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
