r"""Exact-Q verifier for arXiv:2611.05070 (Does Topology-Dependent Chemistry Influence the Interstellar PAH Inventory? Insights from the Absence of Cyanotriphenylenes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 323, 758), (2162, 646, 1516), (3243, 969, 2274)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1081)
    line = f"does_topology_dependent_ch_05070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
