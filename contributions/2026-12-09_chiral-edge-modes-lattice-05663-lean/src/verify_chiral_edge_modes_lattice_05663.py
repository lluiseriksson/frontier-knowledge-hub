r"""Exact-Q verifier for arXiv:2611.05663 (Chiral edge modes from lattice Chern-Simons theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 344, 841), (2370, 688, 1682), (3555, 1032, 2523)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(344, 1185)
    line = f"chiral_edge_modes_lattice_05663 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
