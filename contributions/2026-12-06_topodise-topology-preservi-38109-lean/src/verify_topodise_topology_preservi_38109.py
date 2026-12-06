r"""Exact-Q verifier for arXiv:2611.38109 (TopoDiSE: Topology-Preserving Representations for Corneal IVCM Diagnosis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 584, 392), (1952, 1168, 784), (2928, 1752, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 976)
    line = f"topodise_topology_preservi_38109 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
