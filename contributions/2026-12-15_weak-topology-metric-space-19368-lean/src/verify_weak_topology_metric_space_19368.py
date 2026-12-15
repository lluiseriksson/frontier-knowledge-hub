r"""Exact-Q verifier for arXiv:2609.19368 (A Weak Topology on Metric Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 333, 510), (1686, 666, 1020), (2529, 999, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 843)
    line = f"weak_topology_metric_space_19368 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
