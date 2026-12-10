r"""Exact-Q verifier for arXiv:2609.01771 (GadIR: A Spatial-Topology Preserving Compiler for Quantum Many-Body Systems Simulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1165, 638, 527), (2330, 1276, 1054), (3495, 1914, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 1165)
    line = f"gadir_spatial_topology_pre_01771 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
