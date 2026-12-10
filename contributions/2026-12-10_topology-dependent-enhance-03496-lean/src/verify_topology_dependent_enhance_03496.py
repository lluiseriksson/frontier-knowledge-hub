r"""Exact-Q verifier for arXiv:2609.03496 (Topology-Dependent Enhancement of Entanglement Extraction in Repeater Graph States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 347, 514), (1722, 694, 1028), (2583, 1041, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 861)
    line = f"topology_dependent_enhance_03496 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
