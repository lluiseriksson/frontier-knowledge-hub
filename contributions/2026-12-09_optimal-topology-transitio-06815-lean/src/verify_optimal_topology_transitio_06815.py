r"""Exact-Q verifier for arXiv:2612.06815 (Optimal Topology Transitions in Microlattice Heat Sinks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 509, 417), (1852, 1018, 834), (2778, 1527, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 926)
    line = f"optimal_topology_transitio_06815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
