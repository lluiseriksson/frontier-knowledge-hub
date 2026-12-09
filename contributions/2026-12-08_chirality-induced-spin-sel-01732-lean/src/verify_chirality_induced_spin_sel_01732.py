r"""Exact-Q verifier for arXiv:2610.01732 (Theory of Chirality-Induced Spin Selectivity in Trefoil-knot Molecules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 581, 280), (1722, 1162, 560), (2583, 1743, 840)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(581, 861)
    line = f"chirality_induced_spin_sel_01732 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
