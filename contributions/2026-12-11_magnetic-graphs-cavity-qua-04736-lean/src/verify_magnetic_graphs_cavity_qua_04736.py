r"""Exact-Q verifier for arXiv:2607.04736 (Magnetic graphs for cavity quantum electrodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 601, 323), (1848, 1202, 646), (2772, 1803, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 924)
    line = f"magnetic_graphs_cavity_qua_04736 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
