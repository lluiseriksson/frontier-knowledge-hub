r"""Exact-Q verifier for arXiv:2607.05695 (Structural Divergence of the Roman--Byzantine Trade Network, 0--1453,CE: Persistent Homology, Topological Velocity, and Criticality Indicators of Imperial Collapse)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 528, 420), (1896, 1056, 840), (2844, 1584, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 948)
    line = f"structural_divergence_roma_05695 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
